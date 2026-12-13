#!/usr/bin/env python3
"""Check the loadmod repository before a release or a merge.

    python3 tools/check.py

Checks the skill against the Agent Skills specification, checks that every file
the skill points to exists, runs the bundled scripts on known inputs, checks the
test cases in evals/, checks that the plugin manifests agree with the skill, and
checks that site/loadmod.zip matches the skill.
Needs Python 3.9 or later and nothing else. Exits 1 if anything fails.
"""
import json
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILL = ROOT / 'skills' / 'loadmod'
problems = []


def fail(msg):
    problems.append(msg)


def frontmatter(text):
    m = re.match(r'^---\n(.*?)\n---\n', text, re.S)
    if not m:
        fail('SKILL.md has no YAML frontmatter')
        return {}, text
    fm, meta, key = {}, {}, None
    for line in m.group(1).split('\n'):
        if re.match(r'^\S[^:]*:', line):
            key, _, value = line.partition(':')
            fm[key.strip()] = value.strip().strip('"')
        elif key == 'metadata' and line.startswith('  '):
            k, _, v = line.strip().partition(':')
            meta[k.strip()] = v.strip().strip('"')
    fm['metadata'] = meta
    return fm, text[m.end():]


def check_spec():
    text = (SKILL / 'SKILL.md').read_text()
    fm, body = frontmatter(text)
    name = fm.get('name', '')
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name) or len(name) > 64:
        fail(f'name {name!r} breaks the naming rules')
    if name != SKILL.name:
        fail(f'name {name!r} does not match the folder {SKILL.name!r}')
    desc = fm.get('description', '')
    if not 1 <= len(desc) <= 1024:
        fail(f'description is {len(desc)} characters; the limit is 1024')
    if len(fm.get('compatibility', '')) > 500:
        fail('compatibility is over 500 characters')
    if len(text.splitlines()) > 500:
        fail('SKILL.md is over 500 lines')
    return fm, body


def check_paths():
    files = [SKILL / 'SKILL.md', SKILL / 'PRINCIPLES.md', *sorted((SKILL / 'commands').glob('*.md'))]
    for f in files:
        for ref in re.findall(r'`((?:commands|assets|references|scripts)/[^`<> ]+)`', f.read_text()):
            if not (SKILL / ref).exists():
                fail(f'{f.relative_to(ROOT)} points to {ref}, which does not exist')


def check_commands(body):
    commands = re.findall(r'^\|[^|]*\| `([a-z]+)` \|', body, re.M)
    if len(commands) < 10:
        fail(f'found only {len(commands)} commands in the SKILL.md table')
    for c in commands:
        needed = [f'commands/{c}.md', f'references/failures/{c}.md']
        if c != 'init':
            needed += [f'assets/templates/{c}.md', f'assets/examples/{c}.md']
        for n in needed:
            if not (SKILL / n).exists():
                fail(f'command {c} is missing {n}')
    return commands


def run(args, expect_code=0, expect_text=None):
    r = subprocess.run(args, capture_output=True, text=True, cwd=SKILL / 'scripts')
    if r.returncode != expect_code:
        fail(f'{" ".join(args)} exited {r.returncode}, expected {expect_code}: {r.stdout[-200:]}{r.stderr[-200:]}')
    elif expect_text and expect_text not in r.stdout:
        fail(f'{" ".join(args)} did not print {expect_text!r}: {r.stdout[-200:]}')


def check_scripts():
    py = sys.executable
    run([py, 'contrast.py', '#6B7280', '#FFFFFF'], 0, '4.83:1')
    run([py, 'contrast.py', '#ZZZ', '#fff'], 2)
    run([py, 'copy_lengths.py', 'ios-sub', 'Appointments and invoices'], 0, 'within')
    run([py, 'copy_lengths.py', 'ios-sub', 'Move appointments, pay invoices'], 1, 'OVER')
    run([py, 'readability.py', '--target', '8', "We couldn't load the free times. Your appointment hasn't changed."], 0, 'meets')
    run([py, 'readability.py', '--target', '6', 'Θέλετε να αλλάξετε την ώρα; Το ραντεβού σας δεν άλλαξε.'], 0, 'Sentences: 2.')
    run([py, 'readability.py', '--lang', 'fr', "Nous n'avons pas pu charger les horaires."], 0, 'No grade')
    ex = (SKILL / 'assets/examples/motion.md').read_text()
    css = '\n'.join(re.findall(r'```css\n(.*?)```', ex, re.S))
    tmp = ROOT / 'tools' / '.motion-example.css'
    tmp.write_text(css)
    run([py, 'motion_lint.py', str(tmp)], 0, 'No motion problems')
    tmp.write_text('.a{transition: all 900ms cubic-bezier(.34,1.56,.64,1)}')
    run([py, 'motion_lint.py', str(tmp)], 1)
    tmp.unlink()
    tmp = ROOT / 'tools' / '.reply.md'
    tmp.write_text('# Brief\n' + 'word ' * 380 + '\n```css\n' + 'x ' * 500 + '\n```\n')
    run([py, 'reply_length.py', 'frame', str(tmp)], 0, 'within the 400-word limit')
    tmp.write_text('# Brief\n' + 'word ' * 420)
    run([py, 'reply_length.py', 'frame', str(tmp)], 1, 'OVER')
    tmp.unlink()
    run([py, 'reply_length.py', 'nosuch', '-'], 2)
    shot = ROOT / 'skills' / 'loadmod' / 'evals' / 'critique-sales-dashboard' / 'files' / 'dashboard.png'
    # screenshot.mjs needs Node and Playwright; where both are present, run its three forms.
    page = ROOT / 'site' / '404.html'
    probe = subprocess.run(['node', str(ROOT / 'skills' / 'loadmod' / 'scripts' / 'screenshot.mjs'), str(page), str(ROOT / 'tools' / '.shot.png'), '320', '600'], capture_output=True, text=True) if shutil.which('node') else None
    if probe and 'Not rendered' not in probe.stderr:
        sm = ['node', 'screenshot.mjs', str(page), str(ROOT / 'tools' / '.shot.png'), '320', '600']
        run(sm, 0, 'Wrote')
        run(sm + ['--grey'], 0, 'shot-grey.png')
        (ROOT / 'tools' / '.m.json').write_text('[{"n": 1, "selector": "h1", "severity": "major"}]')
        run(sm + ['--mark', str(ROOT / 'tools' / '.m.json')], 0, 'Wrote')
        for f in ('.shot.png', '.shot-grey.png', '.m.json'):
            (ROOT / 'tools' / f).unlink(missing_ok=True)
    marks = ROOT / 'tools' / '.marks.json'
    out = ROOT / 'tools' / '.marked.svg'
    marks.write_text('[{"n": 1, "box": [10, 10, 30, 20], "severity": "blocker"}, {"n": 2, "box": [50, 40, 20, 20]}]')
    run([py, 'annotate.py', str(shot), str(marks), str(out)], 0, 'Wrote')
    if out.read_text().count('<circle') != 2:
        fail('annotate.py did not draw one marker per finding')
    marks.write_text('[{"n": 1, "box": [90, 10, 30, 20]}]')
    run([py, 'annotate.py', str(shot), str(marks), str(out)], 2, 'outside')
    for f in (marks, out):
        f.unlink()
    for c in ('access', 'component', 'copy', 'critique', 'flow', 'frame', 'layout', 'look', 'map', 'motion', 'page', 'screen', 'states', 'words'):
        run([py, 'reply_length.py', '--list'], 0, c + ' ')
    for s in ('contrast.py', 'readability.py', 'copy_lengths.py', 'motion_lint.py', 'reply_length.py', 'annotate.py'):
        run([py, s, '--help'], 0)


def check_evals():
    cases = [d for d in (SKILL / 'evals').iterdir() if d.is_dir()]
    if not cases:
        fail('evals/ has no test cases')
    for d in cases:
        y = (d / 'case.yaml').read_text() if (d / 'case.yaml').exists() else ''
        if f'name: {d.name}\n' not in y or 'schema_version: "1.1"' not in y:
            fail(f'evals/{d.name}/case.yaml is missing or its name does not match the folder')
        if not (d / 'prompt.md').read_text().startswith('---\n'):
            fail(f'evals/{d.name}/prompt.md has no settings block')
        graders = list((d / 'graders').glob('*.md'))
        if not graders or any(not g.read_text().startswith('---\ntype:') for g in graders):
            fail(f'evals/{d.name} has no graders, or a grader without its header')
        if 'scaffold_script' in y and not (d / 'place-files.sh').exists():
            fail(f'evals/{d.name} names a scaffold script that is missing')
    return len(cases)


def check_manifests(fm):
    plugin = json.loads((ROOT / '.claude-plugin/plugin.json').read_text())
    market = json.loads((ROOT / '.claude-plugin/marketplace.json').read_text())
    version = fm.get('metadata', {}).get('version')
    if plugin.get('name') != fm.get('name'):
        fail('plugin.json name differs from the skill name')
    if plugin.get('version') != version:
        fail(f'plugin.json version {plugin.get("version")} differs from SKILL.md version {version}')
    entry = next((p for p in market.get('plugins', []) if p.get('name') == plugin.get('name')), None)
    if not entry:
        fail('marketplace.json does not list the plugin by its manifest name')
    changelog = (ROOT / 'CHANGELOG.md').read_text()
    if f'## {version}' not in changelog:
        fail(f'CHANGELOG.md has no entry for {version}')


def check_agents():
    r = subprocess.run([sys.executable, str(ROOT / 'tools' / 'build_agents.py'), '--check'], capture_output=True, text=True)
    if r.returncode != 0:
        fail(r.stdout.strip() or r.stderr.strip())


def check_zip():
    r = subprocess.run([sys.executable, str(ROOT / 'tools' / 'build_zip.py'), '--check'], capture_output=True, text=True)
    if r.returncode != 0:
        fail(r.stdout.strip() or r.stderr.strip())
    r = subprocess.run([sys.executable, str(ROOT / 'tools' / 'test_build_zip.py')], capture_output=True, text=True)
    if r.returncode != 0:
        fail('tools/test_build_zip.py failed:\n' + (r.stderr.strip() or r.stdout.strip()))


def main():
    fm, body = check_spec()
    check_paths()
    commands = check_commands(body)
    check_scripts()
    n = check_evals()
    check_manifests(fm)
    check_agents()
    check_zip()
    if problems:
        print(f'{len(problems)} problem(s):')
        for p in problems:
            print(' -', p)
        return 1
    print(f'All checks passed: {len(commands)} commands, {n} test cases, scripts, manifests, reviewer agent, download zip.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
