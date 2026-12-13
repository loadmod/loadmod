#!/usr/bin/env python3
"""Put a critique's findings on the screenshot itself: a numbered box per finding.

Usage:
    python3 annotate.py shot.png --grid grid.png         a copy with a labelled 10% grid,
                                                          to read positions off
    python3 annotate.py shot.png findings.json out.png   the annotated screenshot
    python3 annotate.py shot.png findings.json out.svg   the same as SVG (no Pillow needed)

findings.json is a list, one object per finding, numbered as in the reply:
    [{"n": 1, "box": [x, y, w, h], "severity": "blocker"}, ...]
box is in percent of the image: x and y of the top-left corner, then width and height,
all from 0 to 100, as read off the grid. severity is blocker, major or minor.

PNG output and the grid need the Pillow package; SVG output needs nothing beyond
Python. Without Pillow, the grid is written as SVG. For a web page, prefer
screenshot.mjs --mark, which finds elements by selector and places boxes exactly.

Exit codes: 0 written, 2 bad input.
"""
import base64
import json
import pathlib
import struct
import sys

COLOURS = {'blocker': '#E5484D', 'major': '#F5A524', 'minor': '#3E9BFF'}


def image_size(data):
    if data[:8] == b'\x89PNG\r\n\x1a\n':
        return struct.unpack('>II', data[16:24])
    if data[:2] == b'\xff\xd8':
        i = 2
        while i < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack('>HH', data[i + 5:i + 9])
                return w, h
            i += 2 + struct.unpack('>H', data[i + 2:i + 4])[0]
    raise ValueError('only PNG and JPEG images are supported')


def load_findings(path):
    items = json.loads(pathlib.Path(path).read_text())
    if not isinstance(items, list) or not items:
        raise ValueError('findings.json must be a non-empty list')
    for f in items:
        box = f.get('box')
        if not (isinstance(box, list) and len(box) == 4 and all(isinstance(v, (int, float)) for v in box)):
            raise ValueError(f'finding {f.get("n")}: box must be [x, y, w, h] in percent')
        if any(v < 0 or v > 100 for v in box) or box[0] + box[2] > 100.5 or box[1] + box[3] > 100.5:
            raise ValueError(f'finding {f.get("n")}: box {box} falls outside 0 to 100 percent')
        if f.get('severity', 'major') not in COLOURS:
            raise ValueError(f'finding {f.get("n")}: severity must be blocker, major or minor')
    return items


def geometry(f, w, h):
    x, y, bw, bh = f['box']
    return x * w / 100, y * h / 100, bw * w / 100, bh * h / 100


def badges(findings, w, h, r):
    """Where each number sits: a corner of its box, the first one that clears the numbers
    already placed, so two boxes that start at the same point never stack their numbers."""
    placed, out = [], []
    for f in findings:
        x, y, bw, bh = geometry(f, w, h)
        corners = [(x, y), (x + bw, y), (x, y + bh), (x + bw, y + bh)]
        corners += [(x + k * 2.4 * r, y) for k in range(1, 12) if k * 2.4 * r < bw]
        best = None
        for cx, cy in corners:
            cx, cy = min(max(cx, r + 2), w - r - 2), min(max(cy, r + 2), h - r - 2)
            if all((cx - px) ** 2 + (cy - py) ** 2 > (2.3 * r) ** 2 for px, py in placed):
                best = (cx, cy)
                break
        best = best or (min(max(x, r + 2), w - r - 2), min(max(y, r + 2), h - r - 2))
        placed.append(best)
        out.append(best)
    return out


def svg(image_bytes, mime, w, h, findings=None, grid=False):
    u = max(w, h) / 1000  # one unit: markers stay the same size relative to the image
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">',
           f'<image href="data:{mime};base64,{base64.b64encode(image_bytes).decode()}" width="{w}" height="{h}"/>']
    if grid:
        for i in range(1, 10):
            x, y = w * i / 10, h * i / 10
            out.append(f'<path d="M{x:.1f} 0V{h}M0 {y:.1f}H{w}" stroke="#ff00aa" stroke-opacity=".55" stroke-width="{u:.2f}"/>')
            for tx, ty, t in ((x + 3 * u, 14 * u, i * 10), (3 * u, y - 3 * u, i * 10)):
                out.append(f'<text x="{tx:.1f}" y="{ty:.1f}" font-family="sans-serif" font-size="{12 * u:.1f}" fill="#ff00aa">{t}</text>')
    r = 14 * u
    for f in findings or []:
        x, y, bw, bh = geometry(f, w, h)
        c = COLOURS[f.get('severity', 'major')]
        out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="{6 * u:.1f}" fill="{c}" fill-opacity=".08" stroke="{c}" stroke-width="{3 * u:.1f}"/>')
    # Numbers go on top of every box, so a later box never draws over an earlier number.
    for f, (cx, cy) in zip(findings or [], badges(findings or [], w, h, r + 2 * u)):
        c = COLOURS[f.get('severity', 'major')]
        out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r:.1f}" fill="{c}" stroke="#fff" stroke-width="{2 * u:.1f}"/>')
        out.append(f'<text x="{cx:.1f}" y="{cy + 5.5 * u:.1f}" text-anchor="middle" font-family="sans-serif" font-weight="700" font-size="{16 * u:.1f}" fill="#fff">{int(f["n"])}</text>')
    out.append('</svg>')
    return '\n'.join(out)


def png(src, out, findings=None, grid=False):
    from PIL import Image, ImageDraw, ImageFont
    base = Image.open(src).convert('RGBA')
    w, h = base.size
    s = 2  # draw at twice the size and scale down, so edges are smooth
    layer = Image.new('RGBA', (w * s, h * s), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    u = max(w, h) / 1000 * s

    def font(px):
        try:
            return ImageFont.load_default(size=max(8, int(px)))
        except TypeError:  # Pillow before 10.1 has one fixed-size default font
            return ImageFont.load_default()
    if grid:
        for i in range(1, 10):
            x, y = w * s * i / 10, h * s * i / 10
            d.line([(x, 0), (x, h * s)], fill=(255, 0, 170, 150), width=max(1, int(u)))
            d.line([(0, y), (w * s, y)], fill=(255, 0, 170, 150), width=max(1, int(u)))
            d.text((x + 3 * u, 3 * u), str(i * 10), fill=(255, 0, 170, 255), font=font(13 * u))
            d.text((3 * u, y + 2 * u), str(i * 10), fill=(255, 0, 170, 255), font=font(13 * u))
    r = 14 * u
    boxes = []
    for f in findings or []:
        x, y, bw, bh = (v * s for v in geometry(f, w, h))
        c = COLOURS[f.get('severity', 'major')]
        rgb = tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))
        d.rounded_rectangle([x, y, x + bw, y + bh], radius=6 * u, fill=rgb + (20,), outline=rgb + (255,), width=max(2, int(3 * u)))
        boxes.append(rgb)
    # Numbers go on top of every box, so a later box never draws over an earlier number.
    for f, rgb, (cx, cy) in zip(findings or [], boxes, badges(findings or [], w * s, h * s, r + 2 * u)):
        d.ellipse([cx - r - 2 * u, cy - r - 2 * u, cx + r + 2 * u, cy + r + 2 * u], fill=(255, 255, 255, 255))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rgb + (255,))
        d.text((cx, cy), str(int(f['n'])), fill=(255, 255, 255, 255), font=font(17 * u), anchor='mm')
    layer = layer.resize((w, h), Image.LANCZOS)
    Image.alpha_composite(base, layer).convert('RGB').save(out)


def main():
    args = sys.argv[1:]
    if not args or args[0] in ('-h', '--help'):
        print(__doc__)
        return 0
    try:
        src = pathlib.Path(args[0])
        data = src.read_bytes()
        w, h = image_size(data)
        mime = 'image/png' if data[:4] == b'\x89PNG' else 'image/jpeg'
        if len(args) == 3 and args[1] == '--grid':
            findings, grid, out = None, True, pathlib.Path(args[2])
        elif len(args) == 3:
            findings, grid, out = load_findings(args[1]), False, pathlib.Path(args[2])
        else:
            print('Give a screenshot and either --grid out.png, or findings.json out.png. See --help.')
            return 2
    except (OSError, ValueError, json.JSONDecodeError) as e:
        print(f'Not written: {e}')
        return 2
    if out.suffix.lower() != '.svg':
        try:
            png(src, out, findings, grid)
            print(f'Wrote {out} ({w}x{h})')
            return 0
        except ImportError:
            out = out.with_suffix('.svg')
            print('Pillow is not installed, so writing SVG instead.')
    out.write_text(svg(data, mime, w, h, findings, grid))
    print(f'Wrote {out} ({w}x{h})')
    return 0


if __name__ == '__main__':
    sys.exit(main())
