#!/usr/bin/env python3
"""First look at a repository: propose units and show what is there.

Usage:
    python3 inventory.py REPO_ROOT

Reads only. Prints Markdown. Needs no packages. Uses git when the folder is a
git repository (so ignored files are skipped); walks the folder when it is not.

Output:
  1. Repository state: branch, commit, uncommitted and untracked counts.
  2. Unit candidates: directories that hold a project marker file.
  3. Top-level folders: file counts and main file types.
  4. Documents already present: READMEs, agent rules, plans, logs.

A marker makes a directory a CANDIDATE. The owner decides what is a unit.
"""
import fnmatch
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict

SKIP_DIRS = {'.git', 'node_modules', '__pycache__', '.pytest_cache', '.venv', 'venv',
             '.pio', 'build', 'dist', '_packages'}

# pattern -> kind. Patterns match the file name, not the path.
MARKERS = [
    ('*.kicad_pro', 'Circuit board (KiCad)'),
    ('*.PrjPcb', 'Circuit board (Altium)'),
    ('platformio.ini', 'Firmware (PlatformIO)'),
    ('prj.conf', 'Firmware (Zephyr)'),
    ('west.yml', 'Firmware workspace (Zephyr)'),
    ('sdkconfig.defaults', 'Firmware (ESP-IDF)'),
    ('*.ino', 'Firmware (Arduino)'),
    ('*.ioc', 'Firmware (STM32CubeMX)'),
    ('pyproject.toml', 'Python package'),
    ('setup.py', 'Python package'),
    ('package.json', 'Node package'),
    ('Cargo.toml', 'Rust package'),
    ('go.mod', 'Go module'),
    ('CMakeLists.txt', 'CMake project'),
    ('Dockerfile', 'Service (container)'),
    ('docker-compose.yml', 'Service (compose)'),
    ('compose.yaml', 'Service (compose)'),
    ('*.tf', 'Infrastructure (Terraform)'),
    ('*.f3d', 'CAD model (Fusion 360)'),
    ('*.f3z', 'CAD model (Fusion 360)'),
    ('*.FCStd', 'CAD model (FreeCAD)'),
    ('*.SLDASM', 'CAD model (SolidWorks)'),
    ('*.SLDPRT', 'CAD model (SolidWorks)'),
    ('*.scad', 'CAD model (OpenSCAD)'),
    ('*.blend', '3D model (Blender)'),
    ('*.dxf', 'Drawing or pattern (DXF)'),
    ('*.ipynb', 'Notebook'),
    ('SKILL.md', 'Agent skill'),
]
DOC_NAMES = {'readme.md', 'agents.md', 'claude.md', 'plan.md', 'state.md', 'requirements.md',
             'decisions.md', 'contributing.md', 'changelog.md', 'license', 'license.md',
             'readme-standard.md'}


def git(root, *args):
    try:
        out = subprocess.run(['git', '-C', root] + list(args), capture_output=True, text=True)
        return out.stdout if out.returncode == 0 else None
    except OSError:
        return None


def list_files(root):
    tracked = git(root, 'ls-files', '-z')
    if tracked is not None:
        untracked = git(root, 'ls-files', '-z', '-o', '--exclude-standard') or ''
        t = [f for f in tracked.split('\0') if f]
        u = [f for f in untracked.split('\0') if f]
        return t + u, set(u), True
    files = []
    for d, dirs, names in os.walk(root):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for n in names:
            files.append(os.path.relpath(os.path.join(d, n), root).replace(os.sep, '/'))
    return files, set(), False


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    root = os.path.abspath(sys.argv[1])
    files, untracked, is_git = list_files(root)
    files = [f for f in files if not (set(f.split('/')[:-1]) & SKIP_DIRS)]

    print('# Repository inventory\n')
    if is_git:
        head = (git(root, 'rev-parse', '--short', 'HEAD') or '').strip() or 'no commits'
        branch = (git(root, 'rev-parse', '--abbrev-ref', 'HEAD') or '').strip()
        status = git(root, 'status', '--porcelain') or ''
        modified = [l for l in status.splitlines() if l and not l.startswith('??')]
        print(f'- Git: branch `{branch}`, commit `{head}`')
        print(f'- Uncommitted changes: {len(modified)} files. Untracked: {len(untracked)} files.')
    else:
        print('- Not a git repository. Incremental updates are not possible: each run is a full check.')
    print(f'- Files: {len(files)}\n')

    # unit candidates
    cands = defaultdict(lambda: {'kinds': [], 'markers': []})
    for f in files:
        d, name = os.path.split(f)
        if any(part.startswith('.') for part in d.split('/') if part):
            continue   # agent and tool folders are not units
        for pat, kind in MARKERS:
            if fnmatch.fnmatch(name, pat):
                c = cands[d or '.']
                if kind not in c['kinds']:
                    c['kinds'].append(kind)
                if len(c['markers']) < 3:
                    c['markers'].append(name)
    by_dir = Counter()
    readme_dirs = set()
    for f in files:
        d = os.path.dirname(f) or '.'
        parts = d.split('/')
        for i in range(len(parts)):
            by_dir['/'.join(parts[:i + 1])] += 1
        if d == '.':
            pass
        if os.path.basename(f).lower() == 'readme.md':
            readme_dirs.add(d)
    by_dir['.'] = len(files)

    print('## Unit candidates\n')
    if cands:
        print('| Directory | Kind | Marker files | Files below | README | Inside candidate | Untracked files |')
        print('| --- | --- | --- | --- | --- | --- | --- |')
        dirs = sorted(cands)
        for d in dirs:
            c = cands[d]
            parent = ''
            for other in dirs:
                if other != d and other != '.' and (d + '/').startswith(other + '/'):
                    parent = other
            n_untracked = sum(1 for u in untracked if d == '.' or (u + '/').startswith(d + '/'))
            print(f"| `{d}` | {', '.join(c['kinds'])} | {', '.join('`' + m + '`' for m in c['markers'])} | "
                  f"{by_dir.get(d, 0)} | {'yes' if d in readme_dirs else 'no'} | "
                  f"{'`' + parent + '`' if parent else '-'} | {n_untracked or '-'} |")
        print('\nA candidate inside another candidate is often an implementation folder, not a unit.')
    else:
        print('No marker files found. Units must be found by reading the folders.')

    print('\n## Top-level folders\n')
    print('| Folder | Files | Main file types | README |')
    print('| --- | --- | --- | --- |')
    tops = defaultdict(list)
    for f in files:
        parts = f.split('/')
        tops[parts[0] if len(parts) > 1 else '.'].append(f)
    for t in sorted(tops):
        exts = Counter((os.path.splitext(f)[1].lower() or '(none)') for f in tops[t])
        main_types = ', '.join(f'{e} ×{n}' for e, n in exts.most_common(4))
        print(f"| `{t}` | {len(tops[t])} | {main_types} | {'yes' if t in readme_dirs else 'no'} |")

    print('\n## Documents already present\n')
    docs = [f for f in files if os.path.basename(f).lower() in DOC_NAMES or f.startswith('.claude/')
            or '/.claude/' in f]
    if docs:
        for f in sorted(docs)[:80]:
            print(f'- `{f}`' + ('  (untracked)' if f in untracked else ''))
        if len(docs) > 80:
            print(f'- ... and {len(docs) - 80} more')
    else:
        print('None.')
    stamped = 0
    readmes = [f for f in files if os.path.basename(f).lower() == 'readme.md']
    for f in readmes:
        try:
            with open(os.path.join(root, f), encoding='utf-8', errors='replace') as fh:
                if re.search(r'(?:Commit|Describes):?\**:?\s.*?`[0-9a-f]{7,40}`', fh.read()):
                    stamped += 1
        except OSError:
            pass
    print('\n## Stored context\n')
    print(f'{len(readmes)} READMEs, {stamped} with a commit stamp.')
    print('Stamped READMEs are the stored context: run `context_status.py` and re-read only what changed.'
          if stamped else 'No stamped README. This is a first run: explore each unit in full.')


if __name__ == '__main__':
    main()
