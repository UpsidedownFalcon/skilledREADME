---
name: skilled-readme
description: Write, verify or review a README to the unit-based README standard for hardware, firmware, software, CAD, textile and mixed repositories. Use this skill whenever the user asks to write, update, restructure, sync, check or review a README or repository documentation; wants documentation that a new engineer or a new agent can use without opening source files; changes a pinout, connector, API, protocol, file format, setting, hazard or warning that a README describes; or finishes a change-set that touches a documented unit. Use it even when the user does not name the standard.
compatibility: The scripts need Python 3.8 or later and git. They use no packages. The skill works without the scripts.
metadata:
  version: "0.3.0"
---

# skilledREADME

A README written to this standard gives a brand-new reader, human or agent, the context to use a unit, connect to it or change it without opening its source files. The README is context. It is never a set of instructions for agents.

Read the whole standard before anything else. It is short.

1. If the repository has `README-STANDARD.md` in its root, read that. It wins.
2. If not, read `references/standard.md` in this skill.

The standard has intents, rules and examples. When a rule does not fit the project, satisfy the intent and say in your report which rule you bent. The examples show one domain. They are not a list of what is permitted.

## Pick the mode

| The user wants | Mode | You change files? |
| --- | --- | --- |
| A new README, a rewrite, or an existing README moved to the standard | Write | READMEs only |
| To know if a README still agrees with the source, or a sync after a change | Verify | READMEs only |
| An opinion on a README, or a check before a merge | Review | No |

If the mode is not clear, ask one question.

## Rules for all modes

A wrong README is worse than none: a reader trusts a pin table and damages a board.

- **Source wins.** Take each boundary fact from the source files, not from an older README and not from memory. If they disagree, fix the README. If the source looks wrong, tell the owner. Do not change the source.
- **Do not invent.** A fact you cannot find in the source or in a repository document does not go in. List it as "Not checked", or ask the owner.
- **Ask the owner what the source cannot tell you**, once, before you write: which of two alternatives is in use, what a unit is called, which caveats are hazards, the revision name. Write each answer into a README as a fact, so nobody asks again.
- **No procedures you cannot trace** to a document or the owner. This matters most for units that can injure: energy storage, pyrotechnics, mains voltage, moving parts. Copy their hazards exactly and add no steps of your own.
- **Stay in the READMEs.** Do not edit source, plans, state files or agent rules unless asked. Do not commit.
- **Keep what the owner wrote.** When you remove content, list it in your report with where it went.

## Step 1 for every mode: get context

The READMEs are the stored context. There is no separate cache. The unit tables are the map, the Commit line gives the version, and the `Source:` lines name what each table depends on. So the cost of context depends on whether stamped READMEs exist.

Run `python3 scripts/inventory.py REPO_ROOT`. Its last section says which case applies.

### First run: no stamped READMEs

Explore in full, once. Be thorough here: every later run builds on it.

1. Read the inventory: unit candidates, top-level folders, documents already present.
2. Read existing READMEs and documents as leads, not as facts. They can be stale or wrong.
3. Explore each unit candidate. With sub-agents available, give one unit to each and have it return: what the unit is, its boundary with the source file for each fact, its caveats, and what it could not read. Without sub-agents, do the same one unit at a time.
4. Derive boundary facts with an extractor where one exists, not by reading:
   - KiCad: `scripts/kicad_pads.py BOARD.kicad_pcb REF ...` gives pad-to-net tables. No KiCad needed.
   - Code: public headers, exported functions, the command-line parser, the settings parser, constants that define a format.
   - Binary formats (CAD, some EDA): ask the owner for an export or the values. Otherwise "Not checked".
5. Follow each boundary to the other side. An interface that one unit drives and none receives, or the reverse, is a gap or a missing unit: ask.
6. Check git state. If source files are uncommitted or untracked, tell the owner before writing: links to them are dead on the host. Ask whether to commit first. If not, list them after "Not committed:" in the Commit line.

### Repeat run: stamped READMEs exist

Do not explore again. Run `python3 scripts/context_status.py REPO_ROOT`. For each README it reports one of:

| Status | Do |
| --- | --- |
| Current | Nothing. Do not re-read its sources. |
| Re-derive tables | A named source changed. Re-derive only the tables that name those files. |
| Look for new boundary items | Other files of the unit changed. Read only those files. Add what crosses the boundary. A new folder with a marker file can be a new unit. |
| No commit stamp, or commit not found | Treat this unit as a first run. |

New commits, pulled commits, uncommitted and untracked files all appear in the report. They are the new context. Everything else is already in the READMEs: read the READMEs, not the source.

## Write mode

1. **Map the units.** Apply the unit test: can someone use, make or connect to this as a whole? Each unit starts as a row in its parent. When more than three READMEs change, show the owner the unit map as a table and agree it before writing.
2. **Place each fact once.** Constraints a unit puts on others go in that unit's README. Only what no single child defines goes to the parent.
3. **Sort the caveats** into hazard, warning, information, or plain fact, with the tests in the standard. Most "caveats" are plain facts and belong in a table.
4. **Fill `assets/README-TEMPLATE.md`** in its order. Delete comments and empty sections.
   - Write "At a glance" for the reader deciding whether the unit matters. Say what is not built or not included.
   - Put each hazard and warning in the section it applies to, as an alert: before the step, or after the table. There is no caveats section and no summary list.
   - Under each detail table, name its source: ``Source: `file`.``
5. **Sort existing content:**

   | Content | Goes to |
   | --- | --- |
   | What it is, how to use it, what crosses the boundary, caveats | The README |
   | How the inside works | "Inside" as a map only. The rest is dropped, or kept in a linked file of the unit if the owner wants it. |
   | Test records, dates, progress | The state file. The README keeps a basis word. |
   | Plans, goals, schedules | The plan |
   | Reasons, history, comparisons | The decision log or research documents |
   | A fact another README has | Removed. Name that README. |

6. **Update up the tree.** In the parent's unit table, write each child hazard in a few bold words in the "Hazards, warnings" cell, and group child warnings by affected reader. Hazards continue to the root in that cell. In each affected unit's README, add one alert or sentence in the section it affects, pointing to the detail.
7. **Tighten.** Read "Language" and Appendix C of the standard again, then cut: fragments in tables and bullets, no filler, no sentence the reader would not miss.
8. **Stamp.** Commit line with the current commit and date. Add "Not checked:" and "Not committed:" only when there is something to list.
9. **Run the checker:** `python3 scripts/check_readmes.py REPO_ROOT [SUBDIR ...] [--exclude NAME ...]`. Fix what it finds. Render each Mermaid diagram if a renderer is available.
10. **Report.**

Worked examples, from a fictional project. Copy the structure and the voice, not the content.

| File | Shows |
| --- | --- |
| `references/example-parent.md` | Root README of a product with hardware, firmware and software: at a glance, child hazards and grouped warnings in the unit table, shared boundaries, name cross-reference |
| `references/example-leaf-hardware.md` | A circuit board: pin table, alerts after tables, bold information, basis words |
| `references/example-leaf-software.md` | A program: commands, functions, an alert before a step |

## Verify mode

1. Get context with the repeat-run step. It tells you which READMEs need work.
2. For each README marked "Re-derive tables": derive the named tables again from source, compare row by row, fix the README.
3. For each marked "Look for new boundary items": read the changed files and add or remove boundary items, hazards and warnings.
4. Check caveats in both directions: each hazard and warning here is in the parent's unit table cell and in affected units, and each pointer to this unit still has its detail here.
5. Run `scripts/check_readmes.py` on the unit and its parents.
6. Update the Commit line in every README you compared. Do not stamp a README you did not compare.
7. Report each difference: table, row, README value, source value.

## Review mode

Read only.

1. Run `scripts/context_status.py` and `scripts/check_readmes.py`.
2. Go through Appendix D of the standard.
3. Spot-check two or three rows of each boundary table against source.
4. Findings, most severe first:
   1. A hazard with no alert in place, or missing from the parent's unit table or the root's.
   2. A boundary fact that disagrees with source.
   3. A reader must open a source file to connect to the unit.
   4. A stale stamp: sources changed since the commit in the Commit line.
   5. Broken links, images on a web host, references by number.
   6. Content that breaks an intent: history, plans, reasons, internals, duplicated facts.
   7. Structure and wordiness.

## Scripts

All read only. All print Markdown.

| Script | Use |
| --- | --- |
| `scripts/inventory.py` | First look: unit candidates from marker files, folder contents, documents present, whether stamped READMEs exist |
| `scripts/context_status.py` | What changed since each README's commit: new commits, uncommitted and untracked files, sorted by README |
| `scripts/check_readmes.py` | Mechanical checks: size, commit stamp, named sources, caveat summary sections, alert syntax, links, anchors, web-hosted images, references by number, text-drawn diagrams, long sentences and filler |
| `scripts/kicad_pads.py` | Pad-to-net table of footprints in a `.kicad_pcb` file |

A clean checker report does not mean the README is correct.

## Report format

```markdown
## README report: <unit>

Mode: <write | verify | review>. Context: <first run | repeat run, N files re-read>.

| README | Action | Lines |
| --- | --- | --- |

### Differences between README and source
| README | Table | Row | README said | Source says |
| --- | --- | --- | --- | --- |

### Hazards and warnings added, changed, removed, and where each went

### Content moved or dropped, and where it went

### Not checked, and why

### Uncommitted or untracked files that the READMEs describe

### Questions for the owner

### Rules of the standard that did not fit, and what was done
```

## Agent rules file

`assets/agent-rules.md` is a block for the repository's agent rules file (`AGENTS.md` or `CLAUDE.md`). It makes agents read READMEs before a change and update them in the same change-set. Offer it when the repository lacks it. Add it only when the user agrees.
