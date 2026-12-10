#!/usr/bin/env python3
"""Mechanical checks for READMEs written to the README standard.

Usage:
    python3 check_readmes.py REPO_ROOT [SUBDIR ...] [--exclude NAME ...]

--exclude skips each directory with that name. Use it for folders that are
not units: third-party code, document stores. Empty README files are skipped.

Reads only. Prints a Markdown report. Needs no packages.
It checks what a machine can check. It does not judge content.

Checks for each README.md:
  size      line count against the soft target (400 lines)
  stamp     "**Commit:** `hash`, checked <date>" line
  sources   boundary tables name a source file in code font
  caveats   no summary section of caveats: each one sits in its own section
  alerts    only [!CAUTION] and [!WARNING]; not inside a list or table;
            one alert per level per section
  glance    "At a glance" table has eight rows at most
  links     each relative link and image points to a path that exists
  anchors   each "#heading" link matches a heading in the target file
  images    images stored on a web host and not in the repository
  numbers   references by section number ("section 1.5"), which break
  diagrams  fenced blocks that draw with box characters (not Mermaid)
  style     sentences over 30 words in prose, and filler phrases

Exit code 0 always: the report is for a person or an agent to act on.
"""
import os
import re
import sys

SOFT_LINES = 400
LONG_SENTENCE = 30
GLANCE_ROWS = 8
SKIP_DIRS = {'.git', 'node_modules', '__pycache__', '.pytest_cache', '_packages',
             '.venv', 'venv', '.pio', 'build', 'dist'}
LINK = re.compile(r'(!?)\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)')
HTML_IMG = re.compile(r'<img\b[^>]*?src="([^"]+)"', re.I)
HTML_A = re.compile(r'<a\b[^>]*?href="([^"]+)"', re.I)
NUMREF = re.compile(r'\b[Ss]ections?\s+\d+(?:\.\d+)*\b')
BOX = re.compile(r'[─│┌┐└┘├┤┬┴┼╭╮╰╯═║]')
ALERT = re.compile(r'^(\s*)((?:[-*+]|\d+[.)])\s+)?>\s*\[!([A-Za-z]+)\]')
HOMEMADE = re.compile(r'^\s*>\s*\[(?:i|!|!!|\?)\]', re.I)
STAMP = re.compile(r'^(?:[-*]\s+)?\**(?:Commit|Describes):?\**:?\s.*?`[0-9a-f]{7,40}`', re.M | re.I)
SOURCE_LINE = re.compile(r'^Source:.*`[^`]+`', re.M)
FILLER = ['it is made to', 'the repository contains', 'this repository contains', 'in order to',
          'it should be noted', 'please note', 'note that', 'as well as', 'is designed to',
          'make sure that', 'is able to', 'the purpose of', 'persons']
KINDS = ['size', 'stamp', 'sources', 'caveats', 'alerts', 'glance', 'links', 'anchors', 'images',
         'numbers', 'diagrams', 'style']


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


def is_web(target):
    return bool(re.match(r'https?://', target, re.I))


def check(path):
    with open(path, encoding='utf-8', errors='replace') as f:
        text = f.read()
    lines = text.splitlines()
    here = os.path.dirname(path)
    issues = []
    words = len(text.split())

    if len(lines) > SOFT_LINES:
        issues.append(('size', f'{len(lines)} lines. Soft target: {SOFT_LINES}. '
                               'Move the deepest detail to a linked file in the same unit.'))
    if not STAMP.search(text):
        issues.append(('stamp', 'No "**Commit:** `hash`, checked <date>" line. '
                                'Tools need the commit to find what changed.'))
    if re.search(r'^#{1,6}\s+Boundary\s*$', text, re.M) and not SOURCE_LINE.search(text) \
            and not re.search(r'^\|.*\bSource\b.*\|\s*$', text, re.M):
        issues.append(('sources', 'No source file is named. Add a "Source: `file`" line under each detail table.'))
    for m in re.finditer(r'^#{1,6}\s+(Caveats|Hazards and warnings|Warnings|Known issues)\s*$', text, re.M | re.I):
        issues.append(('caveats', f'Section "{m.group(1)}": caveats have no section of their own. '
                                  'Put each one in the section it applies to, as an alert.'))

    fenced, lang, box_block = False, '', False
    section, in_glance, glance_rows = '', False, 0
    per_section = {}            # (section, level) -> count of alerts
    alert_levels = set()
    long_sentences, filler_hits = [], []
    for n, line in enumerate(lines, 1):
        s = line.lstrip()
        if s.startswith('```'):
            if fenced and box_block:
                issues.append(('diagrams', f'line {n}: a text block draws with box characters. '
                                           'Use Mermaid, or a table for positions.'))
            fenced = not fenced
            lang = s[3:].strip() if fenced else ''
            box_block = False
            continue
        if fenced:
            if lang != 'mermaid' and BOX.search(line):
                box_block = True
            continue
        hm = re.match(r'(#{1,6})\s+(.*?)\s*$', line)
        if hm:
            section = hm.group(2)
            in_glance = section.lower() == 'at a glance'
            continue
        if in_glance and line.startswith('|') and not re.match(r'^\|\s*-', line):
            glance_rows += 1

        # alerts
        am = ALERT.match(line)
        if am:
            level = am.group(3).upper()
            if level not in ('CAUTION', 'WARNING'):
                issues.append(('alerts', f'line {n}: `[!{am.group(3)}]` is not used. Hazard = `[!CAUTION]`, '
                                         'warning = `[!WARNING]`, information = a plain sentence.'))
            else:
                alert_levels.add(level)
                per_section[(section, level)] = per_section.get((section, level), 0) + 1
            if am.group(1) or am.group(2):
                issues.append(('alerts', f'line {n}: an alert inside a list or indented block does not render. '
                                         'Put it at the left margin, before the step or after the table.'))
        elif HOMEMADE.match(line):
            issues.append(('alerts', f'line {n}: home-made marker. Use `> [!CAUTION]` or `> [!WARNING]`.'))
        elif line.startswith('|') and re.search(r'\[!(?:CAUTION|WARNING|NOTE|TIP|IMPORTANT)\]', line, re.I):
            issues.append(('alerts', f'line {n}: an alert inside a table does not render. Put it after the table.'))

        # links and images
        for m in LINK.finditer(line):
            is_img, t = m.group(1) == '!', m.group(3)
            if is_web(t):
                if is_img:
                    issues.append(('images', f'line {n}: image on a web host (`{t[:60]}`). Store it in the unit.'))
                continue
            if re.match(r'[a-z][a-z0-9+.\-]*:', t, re.I):
                continue
            p, _, frag = t.partition('#')
            target = path if not p else os.path.normpath(os.path.join(here, p.replace('%20', ' ')))
            if p and not os.path.exists(target):
                issues.append(('links', f'line {n}: `{t}` does not exist.'))
                continue
            if frag:
                md = os.path.join(target, 'README.md') if os.path.isdir(target) else target
                if md.lower().endswith('.md') and frag.lower() not in headings(md):
                    issues.append(('anchors', f'line {n}: `{t}` has no heading "{frag}".'))
        for t in HTML_IMG.findall(line):
            if is_web(t):
                issues.append(('images', f'line {n}: image on a web host (`{t[:60]}`). Store it in the unit.'))
            elif not os.path.exists(os.path.normpath(os.path.join(here, t))):
                issues.append(('links', f'line {n}: `{t}` does not exist.'))
        for t in HTML_A.findall(line):
            if not is_web(t) and not t.startswith('#') and not re.match(r'[a-z][a-z0-9+.\-]*:', t, re.I) \
                    and not os.path.exists(os.path.normpath(os.path.join(here, t.split('#')[0]))):
                issues.append(('links', f'line {n}: `{t}` does not exist.'))

        for m in NUMREF.finditer(line):
            issues.append(('numbers', f'line {n}: "{m.group(0)}" refers by number. Name the heading.'))

        # style: prose only (not tables, not headings, not comments)
        if not line.startswith('|') and not s.startswith('<!--'):
            low = line.lower()
            for ph in FILLER:
                if re.search(r'\b' + re.escape(ph) + r'\b', low):
                    filler_hits.append((n, ph))
            plain = re.sub(r'`[^`]*`', 'x', re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', line))
            for sent in re.split(r'(?<=[.!?])\s+', plain):
                if len(sent.split()) > LONG_SENTENCE:
                    long_sentences.append((n, len(sent.split())))

    if glance_rows - 1 > GLANCE_ROWS:
        issues.append(('glance', f'"At a glance" has {glance_rows - 1} rows. Keep about six, {GLANCE_ROWS} at most.'))
    for (sec, level), count in per_section.items():
        if count > 1:
            issues.append(('alerts', f'section "{sec}": {count} `[!{level}]` alerts. Merge them into one alert with a list.'))
    for n, count in long_sentences[:8]:
        issues.append(('style', f'line {n}: sentence of {count} words. Split it or cut words.'))
    if len(long_sentences) > 8:
        issues.append(('style', f'... and {len(long_sentences) - 8} more long sentences.'))
    for n, ph in filler_hits[:8]:
        issues.append(('style', f'line {n}: "{ph}". Say the fact directly.'))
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
    print('| README | Lines | Words | ' + ' | '.join(KINDS) + ' |')
    print('| --- | --- | --- | ' + ' | '.join('---' for _ in KINDS) + ' |')
    detail = []
    for r in sorted(readmes):
        n, w, issues = check(r)
        rel = os.path.relpath(r, root)
        counts = [sum(1 for k, _ in issues if k == kind) for kind in KINDS]
        print(f'| `{rel}` | {n} | {w} | ' + ' | '.join(str(c) if c else '-' for c in counts) + ' |')
        if issues:
            detail.append((rel, issues))
    for rel, issues in detail:
        print(f'\n## `{rel}`\n')
        for kind, msg in issues:
            print(f'- **{kind}**: {msg}')
    if not readmes:
        print('\nNo README.md found.')


if __name__ == '__main__':
    main()
