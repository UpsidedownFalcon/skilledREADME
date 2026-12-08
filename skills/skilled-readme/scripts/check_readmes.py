#!/usr/bin/env python3
"""Mechanical checks for READMEs written to the README standard.

Usage:
    python3 check_readmes.py REPO_ROOT [SUBDIR ...] [--exclude NAME ...]

--exclude skips each directory with that name. Use it for folders that are
not units: third-party code, document stores. Empty README files are skipped.

The script only reads files. It prints a Markdown report to stdout.
It checks what a machine can check. It does not judge content.

Checks for each README.md:
  size      line and word count against the soft target (400 lines)
  header    "Describes:" and "Checked against:" lines are present
  caveats   a heading that contains "Caveats" is present
  links     each relative link and image points to a path that exists
  anchors   each "#heading" link matches a heading in the target file
  numbers   references by section number ("section 1.5", "rule 19"),
            which break when the target file changes
  diagrams  fenced blocks that draw with box characters (not Mermaid)

Exit code 0 always: the report is for a person or an agent to act on.
"""
import os
import re
import sys

SOFT_LINES = 400
SKIP_DIRS = {'.git', 'node_modules', '__pycache__', '.pytest_cache', '_packages',
             '.venv', 'venv', '.pio', 'build', 'dist'}
LINK = re.compile(r'(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
HTML_SRC = re.compile(r'<(?:img|a)\b[^>]*?(?:src|href)="([^"]+)"', re.I)
NUMREF = re.compile(r'\b(?:[Ss]ections?|[Rr]ules?)\s+\d+(?:\.\d+)*\b')
BOX = re.compile(r'[─│┌┐└┘├┤┬┴┼╭╮╰╯═║]')


def slug(heading):
    """GitHub-style anchor of a heading."""
    s = heading.strip().lower()
    s = re.sub(r'[`*_~]', '', s)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = re.sub(r'[^\w\- ]', '', s, flags=re.UNICODE)
    return s.replace(' ', '-')


def headings(path, cache={}):
    if path not in cache:
        found, counts, fenced = set(), {}, False
        try:
            with open(path, encoding='utf-8', errors='replace') as f:
                for line in f:
                    if line.lstrip().startswith('```'):
                        fenced = not fenced
                    m = None if fenced else re.match(r'#{1,6}\s+(.*?)\s*#*\s*$', line)
                    if m:
                        s = slug(m.group(1))
                        n = counts.get(s, 0)
                        counts[s] = n + 1
                        found.add(s if n == 0 else f'{s}-{n}')
        except OSError:
            pass
        cache[path] = found
    return cache[path]


def check(path, root):
    with open(path, encoding='utf-8', errors='replace') as f:
        text = f.read()
    lines = text.splitlines()
    here = os.path.dirname(path)
    issues = []
    words = len(text.split())
    if len(lines) > SOFT_LINES:
        issues.append(('size', f'{len(lines)} lines, {words} words. Soft target: {SOFT_LINES} lines. '
                               'Move the deepest detail to a linked file in the same unit.'))
    if not re.search(r'^(?:[-*]\s+)?\**Describes:', text, re.M):
        issues.append(('header', 'No "Describes:" line.'))
    if not re.search(r'^(?:[-*]\s+)?\**Checked against:', text, re.M):
        issues.append(('header', 'No "Checked against:" line.'))
    if not re.search(r'^#{1,6}\s+.*caveats', text, re.M | re.I):
        issues.append(('caveats', 'No "Caveats" heading. Write "None." under it if there are none.'))

    fenced, lang, box_block = False, '', False
    for n, line in enumerate(lines, 1):
        s = line.lstrip()
        if s.startswith('```'):
            if fenced and box_block:
                issues.append(('diagrams', f'line {n}: a text block draws with box characters. '
                                           'Use Mermaid for diagrams, or a table for pin positions.'))
            fenced = not fenced
            lang = s[3:].strip() if fenced else ''
            box_block = False
            continue
        if fenced:
            if lang != 'mermaid' and BOX.search(line):
                box_block = True
            continue
        targets = [m.group(3) for m in LINK.finditer(line)] + HTML_SRC.findall(line)
        for t in targets:
            if re.match(r'[a-z][a-z0-9+.\-]*:', t, re.I):   # http:, mailto:, ...
                continue
            p, _, frag = t.partition('#')
            target = path if not p else os.path.normpath(os.path.join(here, p.replace('%20', ' ')))
            if p and not os.path.exists(target):
                issues.append(('links', f'line {n}: `{t}` does not exist.'))
                continue
            if frag:
                md = target
                if os.path.isdir(md):
                    md = os.path.join(md, 'README.md')
                if md.lower().endswith('.md') and frag.lower() not in headings(md):
                    issues.append(('anchors', f'line {n}: `{t}` has no heading "{frag}".'))
        for m in NUMREF.finditer(line):
            issues.append(('numbers', f'line {n}: "{m.group(0)}" refers by number. Name the heading instead.'))
    return len(lines), words, issues


def main():
    args = sys.argv[1:]
    exclude = set()
    if '--exclude' in args:
        i = args.index('--exclude')
        exclude = set(args[i + 1:])
        args = args[:i]
    if not args:
        sys.exit(__doc__)
    root = os.path.abspath(args[0])
    subs = args[1:] or ['.']
    readmes = []
    for sub in subs:
        for d, dirs, files in os.walk(os.path.join(root, sub)):
            dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS and x not in exclude)
            readmes += [os.path.join(d, f) for f in files
                        if f.lower() == 'readme.md' and os.path.getsize(os.path.join(d, f)) > 0]
    print('# README check\n')
    print('| README | Lines | Words | size | header | caveats | links | anchors | numbers | diagrams |')
    print('| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |')
    detail = []
    kinds = ['size', 'header', 'caveats', 'links', 'anchors', 'numbers', 'diagrams']
    for r in sorted(readmes):
        n, w, issues = check(r, root)
        rel = os.path.relpath(r, root)
        counts = [sum(1 for k, _ in issues if k == kind) for kind in kinds]
        print(f'| `{rel}` | {n} | {w} | ' + ' | '.join(str(c) if c else '-' for c in counts) + ' |')
        shown = [(k, m) for k, m in issues if k != 'numbers']
        if shown:
            detail.append((rel, shown))
    for rel, issues in detail:
        print(f'\n## `{rel}`\n')
        for kind, msg in issues:
            print(f'- **{kind}**: {msg}')
    if not readmes:
        print('\nNo README.md found.')


if __name__ == '__main__':
    main()
