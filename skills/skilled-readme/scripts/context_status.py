#!/usr/bin/env python3
"""Say what changed since each README was last checked.

Usage:
    python3 context_status.py REPO_ROOT

Reads only. Prints Markdown. Needs git and no packages.

How it works:
  - Each README written to the standard has a line
        **Commit:** `abc1234`, checked 2026-12-10. ...
    and names the source file of each table: "Source: `file`" lines and the
    Source column of the boundary table.
  - This script asks git which files changed between that commit and now
    (committed, uncommitted and untracked), and sorts them into:
        sources changed    a named source changed: re-derive the tables that name it
        other changes      other files of the unit changed: look for new boundary items
        current            nothing changed

The READMEs are the stored context. There is no separate cache.

An agent then re-reads only the files listed, not the whole repository.
"""
import os
import re
import subprocess
import sys

SKIP_DIRS = {'.git', 'node_modules', '__pycache__', '.pytest_cache', '.venv', 'venv',
             '.pio', 'build', 'dist', '_packages'}
STAMP = re.compile(r'^(?:[-*]\s+)?\**(?:Commit|Describes):?\**:?\s.*?`([0-9a-f]{7,40})`', re.M | re.I)


def git(root, *args):
    out = subprocess.run(['git', '-C', root] + list(args), capture_output=True, text=True)
    return out.stdout if out.returncode == 0 else None


def commit_exists(root, c):
    return git(root, 'cat-file', '-e', c + '^{commit}') is not None


def changed_since(root, c):
    """Files changed between commit c and HEAD (committed)."""
    out = git(root, 'diff', '--name-only', c, 'HEAD') or ''
    return [f for f in out.splitlines() if f]


def working_tree(root):
    """(modified tracked files, untracked files) relative to repo root."""
    out = git(root, 'status', '--porcelain', '-uall') or ''
    mod, new = [], []
    for line in out.splitlines():
        if len(line) < 4:
            continue
        path = line[3:].split(' -> ')[-1].strip('"')
        (new if line.startswith('??') else mod).append(path)
    return mod, new


def named_sources(text):
    """Paths in code font from "Source:" lines and from the Source column of tables."""
    paths = []
    col = None
    for line in text.splitlines():
        if line.startswith('Source:'):
            paths += re.findall(r'`([^`]+)`', line)
        if line.startswith('|'):
            cells = [c.strip() for c in line.strip().strip('|').split('|')]
            if col is None:
                col = cells.index('Source') if 'Source' in cells else -1
            elif col >= 0 and col < len(cells) and not re.match(r'^:?-+:?$', cells[col]):
                paths += re.findall(r'`([^`]+)`', cells[col])
        else:
            col = None
    # keep things that look like paths, not commands or values
    return sorted({p for p in paths if re.search(r'[./]', p) and ' ' not in p})


def under(path, base):
    base = base.rstrip('/')
    return base in ('', '.') or path == base or path.startswith(base + '/')


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    root = os.path.abspath(sys.argv[1])
    top = git(root, 'rev-parse', '--show-toplevel')
    if top is None:
        print('Not a git repository. Incremental updates are not possible: do a full check.')
        return
    top = top.strip()
    prefix = os.path.relpath(root, top).replace(os.sep, '/')
    prefix = '' if prefix == '.' else prefix + '/'
    head = (git(root, 'rev-parse', '--short', 'HEAD') or '').strip()
    branch = (git(root, 'rev-parse', '--abbrev-ref', 'HEAD') or '').strip()
    mod, new = working_tree(top)

    def rel(paths):  # repo-root paths -> paths relative to REPO_ROOT argument
        return [p[len(prefix):] for p in paths if p.startswith(prefix)]
    mod, new = rel(mod), rel(new)

    print('# Context status\n')
    print(f'- Git: branch `{branch}`, commit `{head or "none"}`')
    print(f'- Uncommitted changes: {len(mod)} files. Untracked: {len(new)} files.\n')

    # READMEs
    readmes = []
    for d, dirs, files in os.walk(root):
        dirs[:] = sorted(x for x in dirs if x not in SKIP_DIRS)
        for f in files:
            if f.lower() == 'readme.md':
                readmes.append(os.path.relpath(os.path.join(d, f), root).replace(os.sep, '/'))
    unit_dirs = {os.path.dirname(r) for r in readmes}

    print('## READMEs\n')
    print('| README | Commit | Status | Sources changed | Other changes in unit | Not committed |')
    print('| --- | --- | --- | --- | --- | --- |')
    detail = []
    for r in sorted(readmes):
        text = open(os.path.join(root, r), encoding='utf-8', errors='replace').read()
        unit = os.path.dirname(r)
        child_units = [u for u in unit_dirs if u != unit and under(u, unit)]

        def own(paths):
            return [p for p in paths if under(p, unit) and p != r
                    and not any(under(p, c) for c in child_units)]
        m = STAMP.search(text)
        sources = named_sources(text)
        if not m:
            print(f'| `{r}` | - | No commit stamp: full check | - | - | - |')
            continue
        c = m.group(1)
        if not commit_exists(top, c):
            print(f'| `{r}` | `{c}` | Commit not found: full check | - | - | - |')
            continue
        all_committed = rel(changed_since(top, c))
        src_paths = [os.path.normpath(os.path.join(unit, s)).replace(os.sep, '/') for s in (sources or [])]

        def is_source(p):
            return any(under(p, s) for s in src_paths)
        # A named source counts even when it sits inside a child unit.
        committed = sorted({p for p in all_committed if p != r and (is_source(p) or p in own(all_committed))})
        dirty = sorted({p for p in mod + new if p != r and (is_source(p) or p in own(mod + new))})
        src_changed = sorted({p for p in committed + dirty if is_source(p)})
        other = sorted({p for p in committed + dirty if not is_source(p)})
        if not committed and not dirty:
            status = 'Current'
        elif src_changed:
            status = 'Re-derive tables'
        else:
            status = 'Look for new boundary items'
        if not sources:
            status += '. No source paths named'
        print(f'| `{r}` | `{c}` | {status} | {len(src_changed) or "-"} | {len(other) or "-"} | {len(dirty) or "-"} |')
        if src_changed or other:
            detail.append((r, src_changed, other, set(dirty)))
    if not readmes:
        print('| (none) | | | | | |')

    for r, src_changed, other, dirty in detail:
        print(f'\n### `{r}`\n')
        for title, items in (('Sources changed', src_changed), ('Other changes in unit', other)):
            if items:
                print(f'{title}:')
                for p in items[:40]:
                    print(f'- `{p}`' + ('  (not committed)' if p in dirty else ''))
                if len(items) > 40:
                    print(f'- ... and {len(items) - 40} more')

    if readmes and not detail:
        print('\nAll stamped READMEs are current. Nothing to re-read.')
    elif detail:
        print('\nRe-read only the files listed above. Unchanged sources need no new check.')


if __name__ == '__main__':
    main()
