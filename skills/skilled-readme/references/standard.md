# README standard

Rules for READMEs that let a new reader, human or agent, understand a project and work with it without opening source files.

**Version:** 0.2, 2026-12-10.

Three layers. **Intents** say what a README is for. **Rules** say how to meet them. **Examples** show one domain and are not rules. If a rule and an intent disagree, the intent wins.

## Intents

| No. | Intent | Statement |
| --- | --- | --- |
| I1 | Context | A README gives a new reader context. It gives no instructions to agents. |
| I2 | Distance | Content is ordered by the reader's distance from the unit: what it is, should I care, how to use it, how to connect to it, how it is built. A reader stops when they have enough. |
| I3 | Boundary | A reader who uses or connects to a unit gets all they need from READMEs, with no source file open. |
| I4 | Source wins | The source is the truth. A README is a copy that the owner keeps current. |
| I5 | One place | Each fact is in one README. Others refer to it. |
| I6 | Current only | A README describes the present. Version control holds the past. Plans hold the future. |
| I7 | Early warning | A reader of an overview cannot miss a hazard or warning that affects them. |
| I8 | Minimum | The fewest words that satisfy I1 to I7. |
| I9 | Plain form | Markdown, Mermaid, tables. Renders on a repository web page and reads as raw text. |

## Terms

| Term | Meaning |
| --- | --- |
| Unit | A thing with a boundary that someone can use, make or connect to as a whole. Not a directory. |
| Boundary | All that crosses into or out of a unit, and all that the unit demands of others. |
| Source | The files that define a unit. |
| Parent, child | A unit that contains other units is their parent. |
| Caveat | A fact that a reader gets wrong if they assume the usual. Three levels: hazard, warning, information. |
| Owner | The person responsible for the unit and its README. |

Examples of units: a product, a circuit board, a firmware image, a program, a library, a housing, a cable, a dataset, a trained model, a deployed service.

Examples of boundary items: connectors and pins, supply rails, messages, file formats, function names, commands, settings, buttons, indicators, mounting dimensions, materials, timing limits, rules that firmware must obey.

## Where READMEs go

1. **One place per unit.** Each unit is described in exactly one place.
2. **Row first.** A unit starts as a row in its parent's unit table. It gets its own README when a row is not enough: it has its own boundary table, its own steps, or a caveat that needs explaining.
3. **Unit root.** A unit's README sits in the unit's top directory. Implementation directories get none. Example: one README for a firmware project, not one each for `src/` and `include/`.
4. **Repository root.** The root README describes the whole product as one unit.
5. **Parents describe relations.** A parent says what its children are and how they relate: connects to, alternative to, replaces, made from. It does not repeat child detail.
6. **Shared boundaries go up.** A boundary that no single child defines is described once, in the closest common parent. Examples: a protocol two units implement, a cable, a signal path through three boards.
7. **Constraints stay with the unit that imposes them.** A rule a unit puts on others is that unit's boundary and lives in its README. Examples: rules a board puts on firmware, call-order rules of a library, handling rules of a part.
8. **Mating interfaces have one table.** An interface belongs to the unit it is on. When both sides have the same table, one README has it and the other names it.
9. **Copies name their source.** When the same thing is in two places, the README says which is the source.
10. **Names agree.** One name per unit everywhere. If directories differ, the root README has a cross-reference table.

A directory that is not a unit can have an index README (a folder of datasheets, third-party code). This standard does not apply to it.

## What a README contains

Fixed order. Omit a section with no content. No numbers in headings.

| Order | Section | Question it answers |
| --- | --- | --- |
| 1 | Title and first sentence | What is this? |
| 2 | Commit line | Which version? How fresh? |
| 3 | At a glance | Should I care? |
| 4 | Use it | How do I use it or get one? |
| 5 | How it fits | What is around it and in it? |
| 6 | Boundary | What do I need to connect to it? |
| 7 | Inside | Where do I go to change it? What is decided? |
| 8 | Related | What else is there to read? |

Hazards and warnings have no section of their own. Each one sits in the section it applies to: see "Hazards, warnings and information".

### Title and first sentence

The title is the unit's name. The first sentence says what the unit is and what it is for, in natural English a non-technical reader understands. One sentence. No abbreviations, no part numbers.

### Commit line

```markdown
**Commit:** `abc1234`, checked 2026-12-10. Board rev B.
```

- The commit is the repository commit the README was checked against. The whole repository at that commit is the source. Tools use the commit to find what changed.
- Add a human version name where one exists: a board revision, a firmware version.
- Add exceptions only when there are any:
  - `Not checked:` what was not compared with source, and why. Stated, never implied.
  - `Not committed:` source files that are uncommitted or untracked. A link to such a file is dead on the host. Commit first where possible.

```markdown
**Commit:** `abc1234`, checked 2026-12-10. Not checked: housing model (binary format). Not committed: `firmware/src`.
```

### At a glance

A two-column table of about six rows, eight at most, for the reader deciding whether the unit matters to them. Fragments, not sentences.

- Pick the facts that reader asks first. Examples: what it does, size, main parts, what it connects to, supply, what you get.
- Say what is **not built or not included** when a reader would assume it is.
- A value that is not measured carries its basis: calculated, target, datasheet.

### Use it

The shortest path to a result. Numbered steps for a procedure, a table for states.

Examples: install and start a program; what the buttons and lights do; build and flash firmware; order or print a part; call a library.

### How it fits

1. One Mermaid diagram: the unit, its neighbours, its direct children. Label each line with what it carries.
2. One unit table:

```markdown
| Unit | What it is | Relation | Hazards, warnings | Described in |
| --- | --- | --- | --- | --- |
```

One step down only. The child README shows the next step. No limit on depth.

The "Hazards, warnings" cell is how a caveat reaches the reader of an overview. Write each child hazard in a few words, in bold. Group child warnings by affected reader: "Firmware: 2 warnings". "None" if there are none.

### Boundary

1. A summary table, one row per interface:

```markdown
| Interface | Direction | Carries | Specification | Connects to | Source |
| --- | --- | --- | --- | --- | --- |
```

2. A detail table for each interface that needs one: pins of a connector, fields of a message, parameters of a function.
3. Each detail table names its source file in a `Source:` line, with the path in code font. This says which file wins, and lets tools re-derive only the tables whose source changed.
4. **State the basis** of a value that is not from source or measurement: datasheet, simulation, calculation, target, not tested.
5. Constraints the unit puts on others go here (rule 7 of "Where READMEs go"). A list that source files refer to can have stable IDs. An ID never changes and is never reused.
6. Describe the boundary, not the internals. A part inside the unit that others connect to is itself a unit: row first.

### Inside

1. A map for the reader who changes the unit: main files and directories by name, and what each holds. Name the folders that are not units (datasheets, third-party code, build output), so nobody has to work it out again.
2. Decisions and constraints as a list. The decision, not the reason. You can name the document that has the reason.

### Related

Link the parent README. Name other documents: plans, requirements, decision logs, research.

## Hazards, warnings and information

A caveat is a fact a reader gets wrong if they assume the usual. It goes in the section it applies to, never in a list of its own.

| Level | Test | How it is written |
| --- | --- | --- |
| Hazard | Can injure a person or destroy hardware or data | `> [!CAUTION]` alert, in place |
| Warning | The unit fails, gives a wrong result or wastes the reader's work if they assume the usual | `> [!WARNING]` alert, in place |
| Information | Unusual, cheap to miss | Plain sentence, in place. **Bold** if important. |

A plain fact is not a caveat. "The order does not include a battery" is a table row.

**In place**

1. Before the step it applies to, or directly after the table it concerns.
2. An alert cannot sit inside a table or a list. Put it after the table and name the row.
3. At most one alert per level in a section. Merge several into one alert with a list.
4. Only `[!CAUTION]` and `[!WARNING]`. No other alert types and no home-made markers.
5. No "Caveats" or "Hazards and warnings" section, and no summary list at the top.

**Up the tree**

6. One level up, the caveat is a few words in the "Hazards, warnings" cell of the child's row in the parent's unit table. The detail stays in the child.
7. A hazard continues up, in that cell, to the root README.
8. A unit that the caveat affects carries it too: one alert or sentence in the section it affects, pointing to the detail.
9. Remove a caveat when it no longer applies.

## References

| Target | How to refer |
| --- | --- |
| Parent README, child README | Direct link. The standard guarantees they exist. |
| A file this README owns in the same unit (image, split-out detail) | Direct link |
| A different README | Name the unit and the heading: the "J1" section of the Sensor pod README |
| A source file | Its name in code font, relative to the unit root. No line numbers. |
| A document outside the repository | Link. For a datasheet, give document number and revision. |

- Do not refer by section number. Numbers break when the target changes. Stable IDs (see "Boundary") are permitted.
- Do not link a file that can move or be deleted without a change to this README.

## Size

1. Soft target: 400 lines per README. An agent reads it in one step and a person can scan the headings.
2. When larger, do these in order:
   1. Remove what breaks an intent: internals, history, reasons, facts another README has.
   2. Move the deepest detail to a linked file in the same unit. Keep the summary table.
   3. Promote a part to a unit.
3. No hard limit. A long README that satisfies the intents is correct.

## Diagrams and images

1. Diagrams are Mermaid. Do not draw with text characters.
2. A diagram shows shape. A table carries facts. Each fact in a diagram is also in a table or text.
3. Photographs and screenshots are permitted as illustration. Each fact they show is also in text.
4. Image files are in the repository, in the unit. An image on a web host is not permitted.
5. Each image has alternative text.

## Language

The intent: the fewest words that keep one meaning, in everyday English.

| Rule | Detail |
| --- | --- |
| Fragments where they fit | Tables, bullets and labels use fragments: "24 V DC, 1 A max". Prose and steps use full sentences. |
| Delete test | Remove each sentence the reader would not miss. Remove each word the sentence does not need. |
| No filler | Not "It is made to", "The repository contains", "in order to", "Use the X section of the Y README". Say the fact or give the link. |
| Everyday words | "people", not "persons". "check", not "examine". No marketing words. |
| Short steps | One action per step. Imperative. About 15 words. |
| Short descriptions | Active voice, present tense. About 20 words. |
| One name per thing | The name the source uses: a net name, a function name, a silkscreen label, a directory name. |
| Complete numbers | Each number has a unit. Each signal has a direction and a level. |
| Defined terms | Define each abbreviation at first use in each README. |
| Present state | No future ("will", "planned"). No past ("previously"). No reasons. |
| Tables first | If it fits a table, use a table. |
| Warning before step | An alert comes before the step it applies to. |

The numbers are soft. Tight never means dropping a unit, a direction or a basis.

## Keep it current

1. The owner keeps the README current, by hand or with an agent. No automated checks are needed.
2. **Trigger.** A change to a boundary fact, a hazard or a warning updates the README in the same change, and the matching cell in the parent and alert in affected units.
3. **Verify.** Derive each boundary table again from its source and compare. Then update the Commit line.
4. **The READMEs are the stored context.** There is no separate cache or index. The unit tables are the map, the Commit line is the version, and the `Source:` lines name what each table depends on.
5. **Incremental.** Only what changed since the commit in the Commit line needs a new look: new commits, pulled commits, uncommitted and untracked files. Unchanged sources are not read again.
6. When source and README disagree, the source is correct.

## Other project files

| File | Holds | Relation to the README |
| --- | --- | --- |
| Agent rules (`AGENTS.md`, `CLAUDE.md`) | Instructions and hard rules for agents | The README has none. The rules file tells agents to read READMEs. |
| Plan | Steps that remain | Not in a README (I6) |
| State or status log | Progress, test records | Not in a README. The README keeps a basis word. |
| Requirements | What the unit must do | Not in a README. The README says what the unit does. |
| Decision log, research | Reasons | Not in a README. The README states the decision and can name the log. |
| Source | The truth | The README copies only the boundary. |

## Appendix A. Examples of boundary content

Examples only. The interface summary table fits a unit of any kind.

| Kind of unit | Use it | Boundary |
| --- | --- | --- |
| Circuit board | Supply, connectors, buttons, lights, how to order | Pin table per connector, rails and limits, buses and addresses, mounting, rules for firmware |
| Firmware | Build, flash, expected behaviour, lights | Target board and version, pin use, messages, settings, states, timing |
| Program or library | Install, start, call | Functions with inputs, outputs and errors; commands; settings; file formats; ports |
| Mechanical part | Print or machine, assemble | Parts list, material and process, critical dimensions, mating parts, fasteners |
| Textile part | Wear, handle, wash limits | Pattern pieces, materials, sizes, positions of sensors and cables |
| Deployed service | Start, stop, restore | Services, hosts and ports, data locations, where credentials are kept (not the values) |
| Dataset or model | Load, run | Schema, units, sample rate, labels, input and output shapes, limits of validity |

## Appendix B. Examples of caveat levels

| Fact | Level | Why |
| --- | --- | --- |
| The MCU pin's pull-up can fire the output stage. | Hazard | Can injure |
| The connector has no reverse-polarity protection. | Hazard | Destroys hardware |
| The command overwrites an existing file without asking. | Hazard | Destroys data |
| A connector is USB-C shaped but carries no USB. | Warning | Reader assumes the usual and it fails |
| The log time is time since power-on, not time of day. | Warning | Wrong result |
| The function blocks until a line arrives. | Warning | Wasted work if called from a UI thread |
| The sample rate is the set rate × 1.024. | Information, bold | Unusual, cheap once known |
| The order does not include a battery. | Not a caveat | Plain fact: a table row |

## Appendix C. Tight writing, before and after

| Before | After |
| --- | --- |
| The tag is a small open-hardware device that a person wears. It is made to record the movement of that person, so that the movements of a group of persons can be compared on one time reference. | The tag is a small open-hardware wearable that records a person's movement, time-synced across a group. |
| The repository contains the design of the circuit board, the design of the housing, and a firmware that tests an assembled board. | (At a glance) In this repo: board design, housing, bring-up firmware |
| To order the board, use the files `bom.csv`, `positions.csv` and the Gerber archive that are in this folder. | Order with `bom.csv`, `positions.csv` and the Gerber archive in this folder. |
| The supply voltage must be in the range from 3.0 V to 3.6 V and the maximum current is 2 mA. | (table cell) 3.0 to 3.6 V, 2 mA max |
| Examine the polarity before you solder the cell pack. | Check polarity before soldering the cell pack. |

## Appendix D. Review checklist

1. Does the first sentence tell a non-technical reader what the unit is, in natural English?
2. Does the Commit line give a commit and a date, and say what was not checked or not committed?
3. Does "At a glance" answer "should I care?" in about six rows, including what is not built?
4. Is each hazard and warning an alert in the section it applies to? Is there no summary list of caveats?
5. Does the unit table name each child hazard and group each child's warnings?
6. Can a reader use the unit from "Use it" alone?
7. Can a reader connect to the unit from "Boundary" alone, with no source file open?
8. Does each detail table name its source, and each unmeasured value its basis?
9. Is each fact in one README only? Are constraints with the unit that imposes them?
10. Is there text about the past, the future or reasons? Remove it.
11. Is there a sentence the reader would not miss? Remove it.
12. Do all links go to a parent README, a child README or a file this README owns? Are all images in the repository?
13. Is each diagram Mermaid, and each fact in it also in a table?
