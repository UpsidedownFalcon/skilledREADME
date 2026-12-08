# skilledREADME

A skill for coding agents that writes, verifies and reviews README files to one standard, so that a new reader can use, connect to or change a project without opening its source files.

- **Describes:** skill version `0.1.0`, README standard version 0.1 (2026-12-08), commit `b16b547` (branch `main`).
- **Checked against:** `SKILL.md`, `references/standard.md`, `assets/README-TEMPLATE.md`, `assets/agent-rules.md`, `scripts/check_readmes.py` and `scripts/kicad_pads.py` in `skills/skilled-readme` at commit `b16b547`, 2026-12-08. The two scripts were run with Python 3.14.8 on Linux. Not checked: Python 3.8 to 3.13; `kicad_pads.py` with a board file that KiCad wrote (it was run with hand-written files only); installation in a project `.claude/skills` directory; agents other than Claude Code.

A skill is a folder of instructions and files that an agent loads for one kind of task. The product is named skilledREADME. The skill, its folder and its command are named `skilled-readme`.

The paths in this README are relative to `skills/skilled-readme`, unless they start with `skills`.

## Caveats

- Verify mode changes README files. Review mode is the only mode that reads only. Affects: users. Detail: "Modes".
- Write mode and Verify mode change README files in place and do not commit. Affects: users who have README changes that are not committed. Detail: "Modes".
- A file `README-STANDARD.md` in the root of the target repository replaces the standard of the skill. Affects: users, owners of a repository that holds an old copy. Detail: "Standard of the target repository".
- `check_readmes.py` exits with code 0 when it finds issues. An automated job that reads the exit code always passes. Affects: users who run the checker in automated checks. Detail: "check_readmes.py".
- A clean report of `check_readmes.py` does not mean that a README is correct. The checker does not compare a README with the source. Affects: users. Detail: "check_readmes.py".
- `check_readmes.py` skips each directory named `build`, `dist`, `venv` and seven more names. It does not report a README in such a directory. Affects: users. Detail: "check_readmes.py".
- `check_readmes.py` reads each argument after `--exclude` as a directory name to skip. A subdirectory argument after `--exclude` is not checked. Affects: users. Detail: "check_readmes.py".
- `kicad_pads.py` prints an empty table and exits with code 0 when no footprint in the board file has a `Reference` property. Affects: users with board files in a different format. Detail: "kicad_pads.py".
- The three example READMEs describe a fictional project. Their links point to files that are not in this repository. Affects: readers of the examples, tools that check all Markdown links. Detail: "How it fits".

## Use it

1. Run `git clone https://github.com/UpsidedownFalcon/skilledREADME.git`.
2. Copy the folder `skills/skilled-readme` into the skills directory of the agent. For Claude Code, the directory is `~/.claude/skills` for all projects or `.claude/skills` in one repository.
3. Start the agent in the repository that needs READMEs.
4. Type `/skilled-readme` and the request. Example: `/skilled-readme Write READMEs for this project`. A request in plain words about a README also starts the skill.
5. Answer the questions of the agent. It asks for facts that the source does not hold.
6. Read the report. Look at the changes with `git diff`. Commit them.

The installed folder is a copy. The source is `skills/skilled-readme` in this repository. Copy the folder again after an update.

| Request | Mode | What the agent does | Changes files |
| --- | --- | --- | --- |
| A new README, a rewrite, or an existing README moved to the standard | Write | Writes READMEs from the source files | Yes: READMEs only |
| A check that a README agrees with the source, or a sync after a change | Verify | Derives each boundary table again, corrects the README | Yes: READMEs only |
| An opinion on a README, or a check before a merge | Review | Returns findings, most severe first | No |

The two scripts also run without an agent. See "check_readmes.py" and "kicad_pads.py".

## How it fits

```mermaid
flowchart LR
    USER["User or owner"]
    AGENT["Coding agent"]
    subgraph REPO["Target repository"]
        SRC["Source files"]
        RM["README files"]
        OVR["README-STANDARD.md"]
        RULES["Agent rules file"]
    end
    subgraph SKILL["skilledREADME"]
        INS["Skill instructions"]
        STD["README standard"]
        TPL["README template"]
        EX["Example READMEs"]
        BLK["Agent rules block"]
        CHK["check_readmes.py"]
        PADS["kicad_pads.py"]
        INS -->|"names as the rules"| STD
        INS -->|"names as the form"| TPL
        INS -->|"names as examples"| EX
    end
    USER -->|"request, answers"| AGENT
    AGENT -->|"report, questions"| USER
    INS -->|"mode steps, report format"| AGENT
    SRC -->|"boundary facts"| AGENT
    OVR -->|"replaces the standard"| AGENT
    AGENT -->|"writes, corrects"| RM
    RM -->|"paths"| CHK
    CHK -->|"Markdown report"| AGENT
    SRC -->|"board file"| PADS
    PADS -->|"pad-to-net tables"| AGENT
    BLK -->|"added when the user agrees"| RULES
```

| Unit | What it is | Relation | Caveats | Described in |
| --- | --- | --- | --- | --- |
| Skill instructions | `SKILL.md`: the three modes, the rules for all modes, the report format | The agent loads it first. It names all other units. | 2 | "Modes" and "Report" |
| README standard | `references/standard.md`: 9 intents, the rules and 3 appendices | Is replaced by `README-STANDARD.md` of the target repository. The template and the examples are made from it. | 1 | [The standard](skills/skilled-readme/references/standard.md) |
| README template | `assets/README-TEMPLATE.md`: the sections of the standard in order, with placeholders | Is made from the standard. Write mode fills it. | None | This table |
| Example READMEs | `references/example-parent.md`, `references/example-leaf-hardware.md`, `references/example-leaf-software.md`: one fictional product, a greenhouse monitor | Are made from the standard. They show structure only. | 1 | This table |
| Agent rules block | `assets/agent-rules.md`: 6 rules that make agents read READMEs before a change and update them in the same change-set | Connects to the agent rules file of the target repository | None | "Agent rules block" |
| `check_readmes.py` | Program that does mechanical checks on all READMEs below a path | Checks a part of the standard. All modes run it. | 4 | "check_readmes.py" |
| `kicad_pads.py` | Program that lists the pad-to-net table of footprints in a KiCad board file | Gives boundary facts to Write mode and Verify mode | 1 | "kicad_pads.py" |

## Boundary

| Interface | Direction | Carries | Specification | Connects to | Source |
| --- | --- | --- | --- | --- | --- |
| Trigger | In | The request of the user | Skill name `skilled-readme`. Command `/skilled-readme <request>`, or a request about a README or repository documentation. | Coding agent | `SKILL.md` |
| Modes | In | The kind of work | "Modes" below | User | `SKILL.md` |
| Standard of the target repository | In | A standard that replaces the standard of the skill | "Standard of the target repository" below | Target repository | `SKILL.md` |
| READMEs | Out | `README.md` files | "READMEs" below | Readers of the target repository | `references/standard.md` |
| Report | Out | What the agent did and what it did not check | "Report" below | User | `SKILL.md` |
| Agent rules block | Out | Rules for agents | "Agent rules block" below | `AGENTS.md` or `CLAUDE.md` of the target repository | `assets/agent-rules.md` |
| `check_readmes.py` | In: command line. Out: text. | Paths in, Markdown report out | "check_readmes.py" below | User, agent | `scripts/check_readmes.py` |
| `kicad_pads.py` | In: command line. Out: text. | Board file in, Markdown tables out | "kicad_pads.py" below | User, agent | `scripts/kicad_pads.py` |

### Modes

| Mode | Reads | Writes | Result |
| --- | --- | --- | --- |
| Write | Source files, existing READMEs, documents of the repository | New and changed READMEs, with rows and caveat lines in the parent READMEs | Report |
| Verify | The README, the source that each boundary table names | Corrections to the README and to caveat lines in parent READMEs. A new `Checked against` line. | Report with one row for each difference |
| Review | The README, 2 or 3 rows of each boundary table in the source | Nothing | Findings, most severe first |

In all modes the agent does these:

| Item | Behaviour |
| --- | --- |
| Files that it changes | READMEs only. It changes source, plans, state files and agent rules files only when the user asks. |
| Commits | None |
| A fact that is not in the source or in a document of the repository | The agent does not write it. It puts the item under "Not checked" or asks the owner. |
| Questions | Together, one time, before it writes. The agent asks one question when the request does not make the mode clear. |
| More than 3 READMEs change | The agent shows a table of the units and gets agreement before it writes. |
| Content that it removes from a README | Listed in the report, with the place it went |
| A README that disagrees with the source | The agent corrects the README. |
| Source that looks wrong | The agent reports it and does not change it. |

Review mode returns findings in this order:

| Order | Finding |
| --- | --- |
| 1 | A safety caveat that is missing from a parent README or from the root README |
| 2 | A boundary fact that disagrees with the source |
| 3 | A fact that a reader who connects to the unit must get from a source file |
| 4 | Broken links and references by number |
| 5 | History, plans, reasons, internals, duplicated facts |
| 6 | Structure and language |

Source: `SKILL.md`.

### Standard of the target repository

| Condition | The standard that the agent reads |
| --- | --- |
| The target repository has `README-STANDARD.md` in its root | That file |
| It does not | `references/standard.md` of the skill |

The agent does not compare the two files. Source: `SKILL.md`.

### READMEs

A README that the skill writes has these sections in this order. A section with no content is omitted, but "Caveats" is always present.

| Section | Question it answers |
| --- | --- |
| Title and first sentence | What is this? |
| Header lines `Describes` and `Checked against` | Which version does this describe? How fresh is it? |
| Caveats | What will hurt me if I assume the usual? |
| Use it | How do I use it or get one? |
| How it fits | What is around it and what is in it? |
| Boundary | What do I need to connect to it? |
| Inside | Where do I go to change it? What is decided? |
| Related | What other documents are there? |

The rules for each section are in [the standard](skills/skilled-readme/references/standard.md). Source: `references/standard.md`.

### Report

The report is Markdown. Its title is `README report: <unit>` and its first line gives the mode.

| Part | Content |
| --- | --- |
| Table of READMEs | README, action, lines |
| Differences between README and source | README, table, row, value in the README, value in the source |
| Caveats | Each caveat added, changed or removed, and the READMEs that it climbed to |
| Content moved or dropped | Each item and where it went |
| Not checked | Each item and the reason |
| Questions for the owner | Facts that the source does not hold |
| Rules of the standard that did not fit | Each rule and what the agent did |

Source: `SKILL.md`.

### Agent rules block

`assets/agent-rules.md` is a Markdown section with the heading "READMEs" and 6 rules. The agent offers it when the target repository does not have it. The agent adds it only when the user agrees.

### check_readmes.py

```
python3 scripts/check_readmes.py REPO_ROOT [SUBDIR ...] [--exclude NAME ...]
```

| Argument | Meaning |
| --- | --- |
| `REPO_ROOT` | Root directory. The report gives paths relative to it. |
| `SUBDIR ...` | Directories below `REPO_ROOT` to search. With none, the checker searches all of `REPO_ROOT`. |
| `--exclude NAME ...` | Skip each directory with one of these names, at each depth. All arguments after `--exclude` are names. |

The checker needs Python 3.8 or later (basis: `SKILL.md`, not tested below 3.14) and no packages. It reads files only.

| Item | Behaviour |
| --- | --- |
| Files that it checks | Each file named `README.md` below the search directories. Upper case and lower case are equal. It skips empty files. |
| Directories that it always skips | `.git`, `node_modules`, `__pycache__`, `.pytest_cache`, `_packages`, `.venv`, `venv`, `.pio`, `build`, `dist` |
| Output | Standard output: the heading `README check`, one table row for each README with the line count, the word count and the count of each check, then one section for each README that has issues |
| No README found | The line `No README.md found.` Also when `REPO_ROOT` does not exist. |
| Exit code | 0 after each run with arguments. 1 with no arguments: the usage text goes to standard error. |

| Check | Reports | Limits |
| --- | --- | --- |
| `size` | More than 400 lines | - |
| `header` | No line that starts with `Describes:`, or none with `Checked against:`. A list marker and bold marks before the word are permitted. | Does not read the values |
| `caveats` | No heading that contains "Caveats" | Does not read the lines below it |
| `links` | A relative link or image whose path does not exist. Reads inline Markdown links and the `src` and `href` of `img` and `a` tags. | Skips links with a scheme such as `https:`. Skips reference-style links and links in fenced blocks. Reports a link in inline code. Reads a link that starts with `/` from the file system root and reports it. |
| `anchors` | A `#heading` part that matches no heading of the target Markdown file. A link to a directory is checked against its `README.md`. | - |
| `numbers` | The words "section" or "rule" with a number after them | The table gives the count only. The report does not give the lines. |
| `diagrams` | A fenced block, not Mermaid, that has box-drawing characters | Does not find diagrams drawn with `+`, `-` and the vertical bar |

Source: `scripts/check_readmes.py`. Basis of the table: the source, and a run on a test directory.

### kicad_pads.py

```
python3 scripts/kicad_pads.py BOARD.kicad_pcb [REF ...]
```

| Arguments | Output on standard output |
| --- | --- |
| Board file only | One table of all footprints: `Reference`, `Value`, `Pads` (the number of pads). The rows are in natural order: `J2` is before `J10`. |
| Board file and one or more references, for example `J1 U1` | For each reference: a line with the reference and the value, then a table with the columns `Pad` and `Net`, in the order of the pad numbers |

| Case | Behaviour |
| --- | --- |
| A pad with no net | The net is shown as `(no net)` |
| Two pads with the same number and the same net | One row |
| A reference that is not in the file | The line `<REF>: not found` on standard error. The other references are printed. Exit code 0. |
| No footprint has a `Reference` property | An empty table. Exit code 0. |
| The file does not exist | A Python error. Exit code 1. |
| No arguments | The usage text on standard error. Exit code 1. |

The script reads the text of the board file. It needs no KiCad installation, Python 3.8 or later (basis: `SKILL.md`, not tested below 3.14) and no packages. It reads the net of a pad in the two forms `(net 3 "GND")` and `(net "GND")`. Basis of the tables: the source, and a run on hand-written files. Not tested with a file that KiCad wrote.

Source: `scripts/kicad_pads.py`.

## Inside

| Path | Content |
| --- | --- |
| `skills/skilled-readme` | The skill. All that an agent needs is in this folder. |
| `SKILL.md` | Name, description and version of the skill. Instructions for the agent: modes, rules, report format. |
| `references/standard.md` | The README standard |
| `references/example-*.md` | The three example READMEs |
| `assets/README-TEMPLATE.md` | The README template |
| `assets/agent-rules.md` | The agent rules block |
| `scripts` | The two programs |
| `LICENSE` | The licence, in the repository root |

Decisions and constraints:

- Instructions for agents are in `SKILL.md` only. A README has none.
- The standard needs no automated checks. The skill works without the scripts.
- The scripts use the Python standard library only.
- The scripts read files only.
- `check_readmes.py` exits with code 0 after each run with arguments. Its report is for a person or an agent to act on.
- When a rule of the standard and an intent of the standard disagree, the intent wins.
- The examples show one domain. They do not limit what the standard permits.
- The skill version is in the front matter of `SKILL.md`. The standard version is in the first lines of `references/standard.md`.

## Related

- The licence is MIT. The text is in `LICENSE`.
