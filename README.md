# skilledREADME

Instructions and tools that teach a coding agent to write, check and review README files, so a new reader can work with a project without opening its source files.

**Commit:** `77547a9`, checked 2026-12-10. Skill version `0.3.0`, README standard version 0.2. Not checked: Python below 3.14; `kicad_pads.py` on a board file written by KiCad; a project `.claude/skills` install; agents other than Claude Code.

## At a glance

| Item | Value |
| --- | --- |
| Does | Writes, verifies and reviews READMEs to the [README standard](skills/skilled-readme/references/standard.md) |
| For | Hardware, firmware, software, CAD, textile and mixed repositories |
| Runs in | A coding agent that loads skills. Checked with Claude Code. |
| Needs | For the scripts: Python 3.8 or later (stated in `SKILL.md`), git. No packages. The skill works without the scripts. |
| Output | `README.md` files in the target repository, and a report |
| In this repo | Skill instructions, the standard, a template, 3 example READMEs, an agent rules block, 4 read-only scripts |
| Not included | Installer, tests, a check that a README agrees with its source without an agent |
| Licence | MIT |

## Use it

1. Run `git clone https://github.com/UpsidedownFalcon/skilledREADME.git`.
2. Copy the folder `skills/skilled-readme` into the agent's skills folder. For Claude Code: `~/.claude/skills`.
3. Start the agent in the repository that needs READMEs.

> [!CAUTION]
> Write and Verify modes change READMEs in place and do not commit. Text they drop from a README that is not committed is lost.

4. Type `/skilled-readme` and the request. Example: `/skilled-readme write READMEs for this project`.
5. Answer the agent's questions. It asks for facts the source does not hold.
6. Read the report. Check the changes with `git diff`. Commit them.

A plain request about a README also starts the skill.

| Request | Mode | What the agent does | Changes files |
| --- | --- | --- | --- |
| A new README, a rewrite, or an existing README moved to the standard | Write | Maps the units, writes each README from source | READMEs only |
| Does a README still agree with the source? A sync after a change. | Verify | Derives the changed tables again, fixes the README, updates the Commit line | READMEs only |
| An opinion on a README, or a check before a merge | Review | Lists findings, most severe first | No |

The installed folder is a copy. The source is `skills/skilled-readme` in this repository: copy it again after an update.

The scripts also run without an agent: see "Scripts".

## How it fits

```mermaid
flowchart LR
    USER["User or owner"]
    AGENT["Coding agent"]
    subgraph REPO["Target repository"]
        SRC["Source files"]
        RM["READMEs"]
        OVR["README-STANDARD.md"]
        RULES["Agent rules file"]
    end
    subgraph SKILL["skilledREADME"]
        INS["Skill instructions"]
        STD["README standard"]
        TPL["README template"]
        EX["Example READMEs"]
        BLK["Agent rules block"]
        SCR["Scripts × 4"]
        INS -->|"names as the rules"| STD
        INS -->|"names as the form"| TPL
        INS -->|"names as examples"| EX
    end
    USER -->|"request, answers"| AGENT
    AGENT -->|"report, questions"| USER
    INS -->|"modes, rules, report format"| AGENT
    SRC -->|"boundary facts"| AGENT
    OVR -->|"replaces the standard"| AGENT
    AGENT -->|"writes, corrects"| RM
    RM -->|"Commit and Source lines"| SCR
    SRC -->|"file list, git changes, board file"| SCR
    SCR -->|"Markdown reports"| AGENT
    BLK -->|"added when the user agrees"| RULES
```

Paths in this table are below `skills/skilled-readme`.

| Unit | What it is | Relation | Hazards, warnings | Described in |
| --- | --- | --- | --- | --- |
| Skill instructions | `SKILL.md`: the modes, the rules for all modes, the report format | The agent loads it first. It names all other units. | **Write and Verify drop text from uncommitted READMEs.** | "Use it", "Modes", "Report" |
| README standard | `references/standard.md`: 9 intents, the rules, 4 appendices | Replaced by `README-STANDARD.md` of the target repository | None | [README standard](skills/skilled-readme/references/standard.md) |
| README template | `assets/README-TEMPLATE.md`: the sections of the standard in order, with placeholders | Made from the standard. Write mode fills it. | None | This table |
| Example READMEs | `references/example-*.md`: parent, hardware leaf, software leaf of one fictional product | Made from the standard. Their links point to files that do not exist. | None | This table |
| Agent rules block | `assets/agent-rules.md`: 6 rules for agents | Goes into the target repository's agent rules file | None | "Boundary" |
| `inventory.py` | First look at a repository: unit candidates, folders, documents | Starts every mode. Says first run or repeat run. | None | "inventory.py" |
| `context_status.py` | What changed since each README's commit | Starts each repeat run. Reads the lines the standard defines. | Users: 1 warning (skipped folders) | "context_status.py" |
| `check_readmes.py` | Mechanical checks of READMEs | Checks a part of the standard | Automated jobs: 1 warning (exit code). Users: 2 warnings (clean report, skipped folders) | "check_readmes.py" |
| `kicad_pads.py` | Pad-to-net tables from a KiCad board file | Gives boundary facts to Write and Verify modes | Users: 1 warning (empty table) | "kicad_pads.py" |

## Boundary

Paths in the Source column and in `Source:` lines are relative to this README.

| Interface | Direction | Carries | Specification | Connects to | Source |
| --- | --- | --- | --- | --- | --- |
| Trigger | In | The user's request | Skill name `skilled-readme`. `/skilled-readme <request>`, or a plain request about a README. | Coding agent | `skills/skilled-readme/SKILL.md` |
| Modes | In | The kind of work | "Modes" | User | `skills/skilled-readme/SKILL.md` |
| Standard override | In | A standard that replaces the skill's | `README-STANDARD.md` in the target repository root wins over `references/standard.md` | Target repository | `skills/skilled-readme/SKILL.md` |
| READMEs | Out | `README.md` files | Sections, order, alerts and language: the [README standard](skills/skilled-readme/references/standard.md) | Readers of the target repository | `skills/skilled-readme/references/standard.md` |
| Report | Out | What the agent did and did not check | "Report" | User | `skills/skilled-readme/SKILL.md` |
| Agent rules block | Out | A Markdown section "READMEs" with 6 rules | Offered when the target repository lacks it. Added only when the user agrees. | `AGENTS.md` or `CLAUDE.md` of the target repository | `skills/skilled-readme/assets/agent-rules.md` |
| Scripts | In: command line. Out: Markdown on standard output. | Paths in, reports out | "Scripts" | User, agent | `skills/skilled-readme/scripts` |
| README lines | In | Commit line and source names of each README | "README lines the scripts read" | READMEs of the target repository | `skills/skilled-readme/scripts/context_status.py` |

### Modes

The request-to-mode table is in "Use it". In all modes:

| Item | Behaviour |
| --- | --- |
| Mode not clear from the request | The agent asks one question |
| Files changed | READMEs only. Source, plans, state files and agent rules only when asked. |
| Commits | None |
| README and source disagree | The agent fixes the README |
| Source looks wrong | Reported, not changed |
| Fact not in source or a repository document | Not written. Listed as "Not checked", or the owner is asked. |
| Questions to the owner | Once, before writing |
| First run: no README has a commit stamp | The agent explores every unit in full |
| Repeat run | The agent reads only what `context_status.py` lists |
| Write mode changes more than 3 READMEs | The agent shows the unit map and agrees it before writing |
| Content removed from a README | Listed in the report with where it went |
| Verify mode Commit line | Updated only in READMEs the agent compared |

Source: `skills/skilled-readme/SKILL.md`.

### Report

Markdown. Title `README report: <unit>`, then a line with the mode and the context (first run, or repeat run with the count of files re-read).

| Part | Content |
| --- | --- |
| README table | README, action, lines |
| Differences between README and source | README, table, row, README value, source value |
| Hazards and warnings | Each one added, changed or removed, and where it went |
| Content moved or dropped | Each item and where it went |
| Not checked | Each item and why |
| Uncommitted or untracked files | Those the READMEs describe |
| Questions for the owner | Facts the source does not hold |
| Rules that did not fit | Each rule of the standard and what was done |

Source: `skills/skilled-readme/SKILL.md`.

### Scripts

Run from `skills/skilled-readme`. All four read only, print Markdown and use no packages. With no arguments each prints its usage text on standard error, exit code 1.

| Script | Command | Needs git |
| --- | --- | --- |
| `inventory.py` | `python3 scripts/inventory.py REPO_ROOT` | No. Without git it walks the folder. |
| `context_status.py` | `python3 scripts/context_status.py REPO_ROOT` | Yes. Without git it prints one line that says so. |
| `check_readmes.py` | `python3 scripts/check_readmes.py REPO_ROOT [SUBDIR ...] [--exclude NAME ...]` | No |
| `kicad_pads.py` | `python3 scripts/kicad_pads.py BOARD.kicad_pcb [REF ...]` | No |

The first three skip each folder named `.git`, `node_modules`, `__pycache__`, `.pytest_cache`, `_packages`, `.venv`, `venv`, `.pio`, `build` or `dist`.

Source: `skills/skilled-readme/scripts`.

#### README lines the scripts read

| Line | Form | Read by |
| --- | --- | --- |
| Commit line | Starts with `Commit` or `Describes`. Bold marks and a list marker are permitted. The commit is 7 to 40 hex digits in code font. | `context_status.py`, `check_readmes.py`, `inventory.py` |
| Source line | Starts with `Source:`. Each name in code font with a `.` or `/` and no space is a path. | `context_status.py` (paths), `check_readmes.py` (present or not) |
| Source column | A table with a header cell `Source`. Names in code font in that column are paths. | `context_status.py` |

Paths are relative to the README's folder. A named folder covers all files below it.

Source: `skills/skilled-readme/scripts/context_status.py`, `skills/skilled-readme/scripts/check_readmes.py`.

#### inventory.py

| Output section | Content |
| --- | --- |
| Repository state | Branch, commit, counts of uncommitted and untracked files, file count |
| Unit candidates | One row per folder that holds a marker file: kind, up to 3 marker files, files below, README yes or no, enclosing candidate, untracked files |
| Top-level folders | File count, 4 most frequent file types, README yes or no |
| Documents already present | Up to 80 files by name: README, agent rules, plan, state, requirements, decisions, contributing, changelog, licence, `README-STANDARD.md`, and all files in `.claude` |
| Stored context | Count of READMEs, count with a commit stamp, and first run or repeat run |

| Kind | Marker files |
| --- | --- |
| Circuit board | `*.kicad_pro`, `*.PrjPcb` |
| Firmware | `platformio.ini`, `prj.conf`, `west.yml`, `sdkconfig.defaults`, `*.ino`, `*.ioc` |
| Package or project | `pyproject.toml`, `setup.py`, `package.json`, `Cargo.toml`, `go.mod`, `CMakeLists.txt` |
| Service, infrastructure | `Dockerfile`, `docker-compose.yml`, `compose.yaml`, `*.tf` |
| CAD, model, drawing | `*.f3d`, `*.f3z`, `*.FCStd`, `*.SLDASM`, `*.SLDPRT`, `*.scad`, `*.blend`, `*.dxf` |
| Notebook | `*.ipynb` |
| Agent skill | `SKILL.md` |

A marker makes a folder a candidate, not a unit. A folder whose path has a part that starts with `.` gives no candidate. With git, ignored files are not counted.

Source: `skills/skilled-readme/scripts/inventory.py`.

#### context_status.py

One row per `README.md`: commit, status, counts of changed sources, other changes and files not committed. Below the table, the changed files of each README, 40 at most per group.

| Status | Meaning |
| --- | --- |
| Current | No file of the unit changed since the README's commit |
| Re-derive tables | A file the README names as a source changed |
| Look for new boundary items | Other files of the unit changed, no named source |
| No commit stamp: full check | The README has no Commit line |
| Commit not found: full check | The commit is not in the repository |

- Changes are committed, uncommitted and untracked files since the README's commit.
- The unit is the README's folder, without each folder below it that has its own README.
- A named source counts even inside a child unit.
- A status ends with "No source paths named" when the README names none.

> [!WARNING]
> A README in a skipped folder (`build`, `dist` and the others in "Scripts") is not listed.

Source: `skills/skilled-readme/scripts/context_status.py`.

#### check_readmes.py

| Argument | Meaning |
| --- | --- |
| `REPO_ROOT` | Root folder. Report paths are relative to it. |
| `SUBDIR ...` | Folders below `REPO_ROOT` to search. With none: all of `REPO_ROOT`. |
| `--exclude NAME ...` | Skip each folder with one of these names, at any depth. **Every argument after `--exclude` is a name.** |

It checks each non-empty file named `README.md`, upper or lower case. Output: one table row per README with line count, word count and a count per check, then the issues of each README. With no README, or a `REPO_ROOT` that does not exist: `No README.md found.`

| Check | Reports | Limits |
| --- | --- | --- |
| `size` | More than 400 lines | - |
| `stamp` | No Commit line | Does not read the date or look up the commit |
| `sources` | A "Boundary" heading, and neither a Source line nor a table row with the word "Source" | Does not test that the files exist |
| `caveats` | A heading "Caveats", "Hazards and warnings", "Warnings" or "Known issues" | - |
| `alerts` | An alert type other than caution and warning. An alert in a list, an indented block or a table. A home-made marker. More than one alert of a level below one heading. | - |
| `glance` | More than 8 rows in "At a glance" | - |
| `links` | A relative link or image whose path does not exist. Reads Markdown links and the `src` and `href` of `img` and `a` tags. | Skips fenced blocks and reference-style links |
| `anchors` | A `#heading` part that matches no heading of the target Markdown file. A folder link is checked against its `README.md`. | - |
| `images` | An image on a web host | - |
| `numbers` | The word "section" with a number after it | - |
| `diagrams` | A fenced block, not Mermaid, with box-drawing characters | Does not find drawings made of `+`, `-` and the vertical bar |
| `style` | Sentences over 30 words outside tables. 13 filler phrases, such as "in order to". | Lists 8 of each at most |

> [!WARNING]
> - The exit code is 0 when issues are found. An automated job that reads the exit code always passes.
> - A clean report does not mean the README is correct. The checker does not compare a README with its source.
> - A README in a skipped folder (`build`, `dist` and the others in "Scripts") is not checked.

Source: `skills/skilled-readme/scripts/check_readmes.py`.

#### kicad_pads.py

| Arguments | Output |
| --- | --- |
| Board file only | One table of all footprints: `Reference`, `Value`, `Pads` (count). Natural order: `J2` before `J10`. |
| Board file and references, such as `J1 U1` | Per reference: a line with reference and value, then a table `Pad`, `Net` in pad order |

| Case | Behaviour |
| --- | --- |
| Pad with no net | Net shown as `(no net)` |
| Two pads with the same number and net | One row |
| Reference not in the file | `<REF>: not found` on standard error. The others are printed. Exit code 0. |
| File does not exist | Python error. Exit code 1. |

It reads the board file as text and needs no KiCad. It reads `footprint` entries, the properties `Reference` and `Value`, and pad nets in the forms `(net 3 "GND")` and `(net "GND")`.

> [!WARNING]
> A footprint with no `Reference` property is left out. A board file with none gives an empty table and exit code 0.

Basis of both tables: the source and a run on a hand-written board file.

Source: `skills/skilled-readme/scripts/kicad_pads.py`.

## Inside

| Path | Content |
| --- | --- |
| `skills/skilled-readme` | The skill. All that an agent needs is in this folder. |
| `skills/skilled-readme/SKILL.md` | Name, description, version. Instructions for the agent. |
| `skills/skilled-readme/references` | The standard and the 3 example READMEs |
| `skills/skilled-readme/assets` | The README template and the agent rules block |
| `skills/skilled-readme/scripts` | The 4 scripts |
| `LICENSE` | MIT licence text |

Decisions and constraints:

- Agent instructions are in `SKILL.md` only. A README has none.
- The READMEs are the stored context. There is no cache or index.
- When a rule of the standard and an intent disagree, the intent wins.
- The examples show one domain. They do not limit what the standard permits.
- The scripts read only and use the Python standard library only.
- The skill version is in the front matter of `SKILL.md`. The standard version is in the first lines of `references/standard.md`.

## Related

- Licence: `LICENSE`.
