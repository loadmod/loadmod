#!/usr/bin/env node
// Render an HTML file to a PNG so a layout can be looked at, not only reasoned about.
//
// Usage:
//   node screenshot.mjs page.html out.png [width] [height]
//   node screenshot.mjs page.html out.png 320 700 --grey     also writes out-grey.png
//   node screenshot.mjs page.html out.png 1440 900 --mark findings.json
//
// --mark draws each finding of a critique on the page before the screenshot: a box around
// the element and its number. findings.json is a list such as
//   [{"n": 1, "selector": "form button[type=submit]", "severity": "blocker"},
//    {"n": 2, "text": "Add to cart", "severity": "major"}]
// "selector" takes a CSS selector; "text" finds the smallest element showing that text.
// A finding that matches nothing is listed and left off; the exit code is then 1.
//
// Needs the "playwright" package and a Chromium or Chrome browser. If either is missing,
// the script says so and exits with code 2; carry on without a render and say that the
// result was not rendered.
import { pathToFileURL } from 'node:url';
import { resolve } from 'node:path';
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';

const args = process.argv.slice(2);
const usage = 'Usage: node screenshot.mjs page.html out.png [width] [height] [--grey] [--mark findings.json]';
if (args.includes('--help') || args.includes('-h')) {
  console.log(usage);
  process.exit(0);
}
const grey = args.includes('--grey');
const mi = args.indexOf('--mark');
const markFile = mi >= 0 ? args[mi + 1] : null;
// Drop --mark and its file only when --mark is there: with mi at -1, mi + 1 would be the input itself.
const rest = args.filter((a, i) => a !== '--grey' && !(mi >= 0 && (i === mi || i === mi + 1)));
const [input, output, w = '390', h = '844'] = rest;
if (!input || !output || (mi >= 0 && !markFile)) {
  console.error(usage);
  process.exit(2);
}
let findings = [];
if (markFile) {
  try {
    findings = JSON.parse(readFileSync(markFile, 'utf8'));
    if (!Array.isArray(findings) || !findings.every(f => f.n && (f.selector || f.text))) throw new Error('each finding needs n and a selector or text');
  } catch (e) {
    console.error('Not rendered: ' + markFile + ': ' + e.message);
    process.exit(2);
  }
}

let chromium;
try {
  ({ chromium } = await import('playwright'));
} catch {
  try {
    // Falls back to a globally installed copy (NODE_PATH), which ESM import does not search.
    ({ chromium } = createRequire(import.meta.url)('playwright'));
  } catch { /* handled below */ }
}
if (!chromium) {
  console.error('Not rendered: the "playwright" package is not installed.');
  process.exit(2);
}

let browser;
try {
  browser = await chromium.launch();
} catch {
  try {
    browser = await chromium.launch({ channel: 'chrome', args: ['--no-sandbox'] });
  } catch {
    console.error('Not rendered: no Chromium or Chrome browser could be started.');
    process.exit(2);
  }
}

const page = await browser.newPage({ viewport: { width: Number(w), height: Number(h) }, deviceScaleFactor: 2 });
await page.goto(/^https?:/.test(input) ? input : pathToFileURL(resolve(input)).href);
let missed = [];
if (findings.length) {
  missed = await page.evaluate((list) => {
    const colours = { blocker: '#E5484D', major: '#F5A524', minor: '#3E9BFF' };
    const byText = (t) => {
      let best = null;
      for (const el of document.body.querySelectorAll('*')) {
        if (el.closest('[data-loadmod-mark]') || !el.textContent.includes(t)) continue;
        const r = el.getBoundingClientRect();
        if (r.width && r.height && (!best || r.width * r.height < best.r.width * best.r.height)) best = { el, r };
      }
      return best && best.el;
    };
    const out = [], spots = [];
    for (const f of list) {
      let el = null;
      try { el = f.selector ? document.querySelector(f.selector) : byText(f.text); } catch { el = null; }
      const r = el && el.getBoundingClientRect();
      if (!r || !r.width || !r.height) { out.push(f.n + ' (' + (f.selector || f.text) + ')'); continue; }
      const c = colours[f.severity] || colours.major, pad = 4;
      const box = document.createElement('div');
      box.setAttribute('data-loadmod-mark', '');
      box.style.cssText = `position:absolute;z-index:2147483647;pointer-events:none;left:${r.left + scrollX - pad}px;top:${r.top + scrollY - pad}px;width:${r.width + 2 * pad}px;height:${r.height + 2 * pad}px;border:3px solid ${c};border-radius:8px;background:${c}14;box-sizing:border-box`;
      const tag = document.createElement('div');
      tag.textContent = f.n;
      const bx = r.left + scrollX - pad, by = r.top + scrollY - pad;
      // A number that would land on one already placed slides right along the box's top edge.
      let lx = bx < 16 ? 2 : -14, ly = by < 16 ? 2 : -14;
      while (spots.some(p => Math.hypot(p[0] - (bx + lx), p[1] - (by + ly)) < 32) && lx < r.width) lx += 34;
      spots.push([bx + lx, by + ly]);
      tag.style.cssText = `position:absolute;left:${lx}px;top:${ly}px;width:28px;height:28px;border-radius:50%;background:${c};color:#fff;border:2px solid #fff;font:700 15px/24px system-ui,sans-serif;text-align:center;box-sizing:border-box`;
      box.append(tag);
      document.body.append(box);
    }
    return out;
  }, findings);
  if (missed.length) console.error('Not marked, nothing matched: ' + missed.join(', '));
}
await page.screenshot({ path: output, fullPage: true });
console.log('Wrote ' + output);
if (grey) {
  await page.addStyleTag({ content: 'html { filter: grayscale(1); }' });
  const greyPath = output.replace(/\.png$/i, '') + '-grey.png';
  await page.screenshot({ path: greyPath, fullPage: true });
  console.log('Wrote ' + greyPath);
}
await browser.close();
if (missed.length) process.exit(1);
