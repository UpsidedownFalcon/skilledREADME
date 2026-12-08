---
name: skilled-readme
description: Write, verify or review a README to the unit-based README standard for hardware, firmware, software, CAD, textile and mixed repositories. Use this skill whenever the user asks to write, update, restructure, sync, check or review a README or repository documentation; wants documentation that a new engineer or a new agent can use without opening source files; changes a pinout, connector, API, protocol, file format, setting or caveat that a README describes; or finishes a change-set that touches a documented unit. Use it even when the user does not name the standard.
compatibility: The two scripts need Python 3.8 or later. They use no packages. The skill works without the scripts.
metadata:
  version: "0.1.0"
---

# skilledREADME

A README written to this standard gives a brand-new reader, human or agent, the context to use a unit, connect to it or change it without opening its source files. The README is context. It is never a set of instructions for agents.

The standard is short and you must read all of it before you do anything else:

1. If the repository has `README-STANDARD.md` in its root, read that file. It is the source and it wins.
2. If not, read `references/standard.md` in this skill.

The standard has intents, rules and examples. When a rule does not fit the project in front of you, satisfy the intent and say in your report which rule you bent and why. The examples in the standard and in this skill show one domain. They are not a list of what is permitted.

## Pick the mode

| The user wants | Mode | You change files? |
| --- | --- | --- |
| A new README, a rewrite, or an existing README moved to the standard | Write | Yes: READMEs only |
| To know if a README still agrees with the source, or a sync after a change | Verify | Yes: READMEs only |
| An opinion on a README, or a check before a merge | Review | No |

If the request does not make the mode clear, ask one question.

## Rules for all modes

These exist because a wrong README is worse than no README: a reader trusts a pin table and damages a board.

- **Source wins.** Take each boundary fact from the source files, not from an older README and not from memory. If the source and the README disagree, correct the README. If the source looks wrong, report it to the owner. Do not change the source.
- **Do not invent.** If you cannot find a fact in the source or in a document of the repository, do not write it. Put the item under "Not checked" in the header line, or ask the owner.
- **Ask the owner what the source cannot tell you.** Examples: which of two alternative units is in use, what a unit is called, where a part sits on the product, which caveats are safety caveats, what the revision is called. Ask these together, one time, before you write.
- **Do not write procedures that you cannot trace to a document or to the owner.** This matters most for units that can injure a person: energy storage, pyrotechnics, mains voltage, moving parts. For these units, copy the caveats exactly and add none of your own steps.
- **Stay in the READMEs.** Do not edit source, plans, state files or agent rules files unless the user asks. Do not commit.
- **Keep what the owner wrote.** When you remove content from a README, list it in your report with the place it went, or say that it is dropped and why.

## Write mode

1. **Map the units.** List the directories. Apply the unit test of the standard: can a person or an agent use, make or connect to this thing as a whole? Decide for each unit: a row in the parent README, or its own README. A unit starts as a row. When more than three READMEs change, show the owner the unit map as a table and get agreement before you write.
2. **Read the source for the boundary.** Derive each boundary table from the files that define it.
   - KiCad: run `scripts/kicad_pads.py BOARD.kicad_pcb REF ...` to get the pad-to-net table of each connector and device. It needs no KiCad installation.
   - Code: read the public headers, exported functions, command-line parser, settings parser and the constants that define a format.
   - CAD and other binary formats: ask the owner for an export or for the values. Mark what you could not read as "Not checked".
3. **Collect the caveats.** Sources: lists of known issues, warnings in existing documents, comments in code that say "never", "must not" or "do not", open items. For each caveat, write the fact, who it affects, and where the detail is. Mark the safety caveats. Then apply the climb rule: the line goes into each parent README up to the one that contains the cause and all that it affects. Safety caveats go to the root README.
4. **Fill `assets/README-TEMPLATE.md`** in its order. Delete the comments and the empty sections. Keep "Caveats".
5. **Sort existing content.** Each part of an existing README goes to one of these places:

   | Content | Goes to |
   | --- | --- |
   | What it is, how to use it, what crosses the boundary, caveats | The README, in the section of the standard |
   | How the inside works | "Inside" as a map only. The rest is dropped, or stays in a linked file of the unit if the owner wants it. |
   | Test records, dates of tests, progress | The state or status file of the project. The README keeps a basis word: measured, simulation, not tested. |
   | Plans, goals, schedules | The plan |
   | Reasons, history, comparison of options | The decision log or research documents |
   | A fact that a different README has | Removed. Name the README that has it. |

6. **Update the parents.** Add or correct the row in the unit table, the relation, and the caveat lines.
7. **Run the checker:** `python3 scripts/check_readmes.py REPO_ROOT [SUBDIR ...] [--exclude NAME ...]`. Correct what it finds. Render each Mermaid diagram if a renderer is available.
8. **Report** in the format below.

For worked examples, read the files below. The project in them is fictional. Copy the structure, not the content.

| File | Shows |
| --- | --- |
| `references/example-parent.md` | The root README of a product with hardware, firmware and software: unit table, climbed caveats, shared boundaries, a name cross-reference |
| `references/example-leaf-hardware.md` | A circuit board with no children: connector pin table, basis words |
| `references/example-leaf-software.md` | A program with no children: commands, functions, output file |

## Verify mode

1. Read the header lines of the README: what it describes and what it was last checked against.
2. For each detail table in "Boundary", derive the table again from the source that it names. Compare row by row. Correct the README where they differ.
3. Check the caveats in the two directions. Each caveat of this unit that crosses its boundary has a line in each parent README that it climbs to. Each caveat line that points to this unit still has its detail here. Remove lines for caveats that no longer apply.
4. Run `scripts/check_readmes.py` on the unit and its parents. Correct broken links, references by number, and missing header lines.
5. Update `Checked against` with what you compared in this run and the date. List what you did not check. Do not claim a check that you did not do.
6. Report each difference: table, row, value in the README, value in the source.

## Review mode

Read only. Do not rewrite.

1. Run `scripts/check_readmes.py`.
2. Go through the review checklist in Appendix C of the standard.
3. Spot-check two or three rows of each boundary table against the source.
4. Return the findings in this order, most severe first:
   1. A safety caveat that is missing from a parent README or from the root README.
   2. A boundary fact that disagrees with the source.
   3. A reader who connects to the unit must open a source file to get a fact.
   4. Broken links and references by number.
   5. Content that breaks an intent: history, plans, reasons, internals, duplicated facts.
   6. Structure and language.

## Scripts

| Script | Use |
| --- | --- |
| `scripts/check_readmes.py` | Mechanical checks on all READMEs below a path: size, header lines, Caveats heading, links, anchors, references by number, diagrams drawn with text characters. Prints a Markdown report. Reads only. |
| `scripts/kicad_pads.py` | Pad-to-net table of footprints in a `.kicad_pcb` file. Prints Markdown tables. Reads only. |

The checker finds what a machine can find. A clean checker report does not mean that the README is correct.

## Report format

```markdown
## README report: <unit>

Mode: <write | verify | review>

| README | Action | Lines |
| --- | --- | --- |

### Differences between README and source
| README | Table | Row | README said | Source says |
| --- | --- | --- | --- | --- |

### Caveats added, changed, removed, and where each one climbed to

### Content moved or dropped, and where it went

### Not checked, and why

### Questions for the owner

### Rules of the standard that did not fit, and what was done
```

## Agent rules file

`assets/agent-rules.md` is a block for the agent rules file of a repository (`AGENTS.md` or `CLAUDE.md`). It makes agents read READMEs before a change and update them in the same change-set. Offer it when the repository does not have it. Add it only when the user agrees.
