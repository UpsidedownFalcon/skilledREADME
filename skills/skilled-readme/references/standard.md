# README standard

Rules for READMEs that let a new reader, human or agent, understand a project and work with it without opening its source files.

**Version:** 0.1, 2026-12-08.

The standard has three layers. **Intents** say what a README is for. **Rules** say how to meet the intents. **Examples** show the rules in a specific domain. The examples are not rules. When a rule and an intent disagree, the intent wins.

## Intents

| No. | Intent | Statement |
| --- | --- | --- |
| I1 | Context | A README gives a new reader context and understanding. It gives no instructions to agents. |
| I2 | Distance | Content goes in the order of the reader's distance from the unit: what it is, how to use it, how to connect to it, how it is built. A reader stops when they have enough. |
| I3 | Boundary | A reader who uses or connects to a unit gets all they need from READMEs. They do not open source files. |
| I4 | Source wins | The source is the truth. A README is a copy that the owner keeps current. |
| I5 | One place | Each fact is in one README. Other READMEs refer to it. |
| I6 | Current only | A README describes the present state. Version control holds the past. Plans hold the future. |
| I7 | Early warning | A reader of an overview cannot miss a caveat that affects them. |
| I8 | Minimum | A README holds the least text that satisfies I1 to I7. |
| I9 | Plain form | A README is Markdown with Mermaid diagrams and tables. It renders on a repository web page and is readable as raw text. |

## Terms

| Term | Meaning |
| --- | --- |
| Unit | A thing with a boundary that a person or an agent can use, make or connect to as a whole. A unit is not a directory. |
| Boundary | All that crosses into or out of a unit. |
| Source | The files that define a unit. |
| Parent, child | A unit that contains other units is their parent. |
| Caveat | A fact that a reader gets wrong if they assume the usual behaviour. |
| Safety caveat | A caveat that can injure a person or destroy hardware or data. |
| Owner | The person who is responsible for the unit and its README. |

Examples of units: a product, a circuit board, a firmware image, a program, a library, a housing, a cable, a dataset, a trained model, a server deployment.

Examples of boundary items: connectors and pins, supply rails, messages, file formats, function names, commands, settings, buttons, indicators, mounting dimensions, materials, timing limits.

## Where READMEs go

1. **One place for each unit.** Each unit is described in exactly one place.
2. **Row first.** A unit starts as one row in the unit table of its parent README. It gets its own README when a row is not enough. A row is not enough when the unit has its own boundary table, its own steps for use, or a caveat that needs an explanation.
3. **Unit root.** The README of a unit is in the top directory of that unit. Directories that hold the implementation of a unit get no README. Example: a firmware project has one README, not one for each of `src/` and `include/`.
4. **Repository root.** The root README describes the whole product or system as one unit.
5. **Parents describe relations.** A parent README says what its children are and how they relate. It does not repeat the detail of a child. The relations are: connects to, is an alternative to, replaces, is made from.
6. **Shared boundaries go up.** A boundary that belongs to no single child is described one time, in the README of the closest common parent. Examples: a message protocol that two units use, a cable between two units, a signal path that goes through three boards. Each child README names the shared boundary and links to the parent.
7. **Mating interfaces have one table.** An interface belongs to the unit that it is on. When two units have the same table for the two sides of a connection, one README has the table and the other names it.
8. **Copies name their source.** When the same thing is in two places, the README says which one is the source. Examples: a generated file that is copied to a second directory, a header file that two projects share.
9. **Names agree.** A unit has one name in all READMEs. If the directories use different names for the same thing, the root README has a cross-reference table.

A directory that is not a unit can have an index README. Examples: a folder of datasheets, third-party code. This standard does not apply to those files.

## What a README contains

The sections are in a fixed order. Omit a section that has no content. Do not omit Caveats: write "None." Do not put numbers in headings.

| Order | Section | Question it answers |
| --- | --- | --- |
| 1 | Title and first sentence | What is this? |
| 2 | Header lines | Which version does this describe? How fresh is it? |
| 3 | Caveats | What will hurt me if I assume the usual? |
| 4 | Use it | How do I use it or get one? |
| 5 | How it fits | What is around it and what is in it? |
| 6 | Boundary | What do I need to connect to it? |
| 7 | Inside | Where do I go to change it? What is decided? |
| 8 | Related | What other documents are there? |

### Title and first sentence

The title is the name of the unit. The first sentence says what the unit is and what it is for. Write it for a reader with no technical knowledge: no abbreviations, no part numbers.

### Header lines

```markdown
- **Describes:** <version of the unit>
- **Checked against:** <source files>, <their commit or date>, <date of the check>. Not checked: <items>.
```

- `Describes` identifies the version of the unit. Examples: a board revision, a firmware version string, a commit, the date of a model export.
- `Checked against` names the source that the README was last compared with. List what was not checked. An honest "Not checked" is better than an implied check.

### Caveats

1. Write each caveat as one line: the fact, then `Affects:` and the readers or units that it affects.
2. Put safety caveats first. Start each with `**Safety.**`
3. The README of the unit where the caveat starts has the full detail. Put the detail in the section where it belongs and name that section in the caveat line.
4. **Caveats climb.** Repeat the one-line caveat in the README of each parent, up to the README that contains the cause and all that it affects. Name the README that has the detail.
5. A safety caveat climbs to the root README.
6. The README of an affected unit also lists the caveat.
7. A caveat that affects only the inside of its unit does not climb.
8. Remove a caveat when it no longer applies.

### Use it

Give the shortest path to a result. Use numbered steps for a procedure and a table for states.

Examples: how to install and start a program; what the buttons and lights of a device do; how to build and download a firmware; how to order or print a part; how to call a library.

### How it fits

1. One Mermaid diagram that shows the unit, its neighbours and its direct children. Label each line with what it carries.
2. One unit table:

```markdown
| Unit | What it is | Relation | Caveats | Described in |
| --- | --- | --- | --- | --- |
```

Show one step down only. A child README shows the next step. There is no limit on the number of steps.

### Boundary

1. One summary table with one row for each interface:

```markdown
| Interface | Direction | Carries | Specification | Connects to | Source |
| --- | --- | --- | --- | --- | --- |
```

2. Detail tables below it, one for each interface that needs one. Examples: a pin table for a connector, a field table for a message, a parameter table for a function.
3. Each detail table names its source file.
4. **State the basis** of a value that does not come from the source or from a measurement. The bases are: datasheet, simulation, calculation, not tested.
5. Describe the boundary. Do not describe internals. A part inside the unit that other parts connect to is itself a unit: use the row-first rule.

### Inside

1. A map for the reader who changes the unit: the main files and directories by name, and what each one holds.
2. Decisions and constraints, as a list. State the decision, not the reason. You can name the document that has the reason.

### Related

Link the parent README. Name other documents: plans, requirements, decision logs, research.

## References

| Target | How to refer |
| --- | --- |
| Parent README, child README | Direct link. The standard guarantees that they exist. |
| A file that this README owns in the same unit (image, split-out detail file) | Direct link. |
| A different README | Name the unit and the heading. Example: "the Boundary section of the MCU board README". |
| A source file | Name the file in code font, relative to the unit root. No line numbers. |
| A document outside the repository | Link. For a datasheet, give the document number and revision. |

- Do not refer by section number or rule number. Numbers break when the target changes.
- Do not link a file that can move or be deleted without a change to this README.

## Size

1. The soft target is 400 lines for one README. An agent then reads the file in one step, and a person can scan the headings.
2. When a README is larger, do these in order:
   1. Remove content that breaks an intent: internals, history, reasons, facts that a different README has.
   2. Move the deepest detail to a linked file in the same unit. Keep the summary table in the README. Example: byte-level formats move to `docs/formats.md`.
   3. Promote a part to a unit with its own README.
3. There is no hard limit. A long README that satisfies the intents is correct.

## Diagrams and images

1. Diagrams are Mermaid. Do not draw with text characters.
2. A diagram shows shape. A table carries facts. Each fact in a diagram is also in a table or in text.
3. Photographs and screenshots are permitted as illustration. Each fact that an image shows is also in text.
4. Image files are in the repository, in the unit. Do not use an image that is stored only on a web host.
5. Each image has alternative text.

## Language

The intent is text that a reader understands on the first read and that has one meaning. The numbers are soft: one or two words more is acceptable when the sentence keeps one idea.

| Rule | Detail |
| --- | --- |
| Short instructions | One instruction in each sentence. Imperative. Numbered steps. About 20 words. |
| Short descriptions | Active voice, present tense. About 25 words. |
| Short paragraphs | One topic. About six sentences. |
| One name for each thing | Use the name that the source of truth uses. Examples: a net name, a function name, a silkscreen label, a directory name. |
| Complete numbers | Each number has a unit. Each signal has a direction and a level. |
| Defined terms | Define each abbreviation and term at its first use in each README. |
| Present state | No future ("will", "planned"). No past ("previously", "was changed"). No reasons. |
| No filler | No marketing words. No sentence that the reader can skip. |
| Tables first | If content fits a table, use a table. |
| Warning before step | A warning comes before the step that it applies to. |

## Keep it current

1. The owner keeps the README current. The owner can do this manually or with an agent. The standard needs no automated checks.
2. **Trigger.** A change to anything in the Boundary or Caveats of a unit updates its README in the same change. A new or changed caveat also updates the line in each parent README.
3. **Verify.** To verify a README, derive each boundary table again from the source and compare. Then update `Checked against`.
4. When the source and the README disagree, the source is correct. Correct the README.

## Other project files

| File | Holds | Relation to the README |
| --- | --- | --- |
| Agent rules (`AGENTS.md`, `CLAUDE.md`) | Instructions and hard rules for agents | The README has none of these. The rules file tells agents to read READMEs. |
| Plan | Steps that remain | Not in a README (I6). |
| State or status log | Progress, test status, verification records | Not in a README. The README gives the result as a basis word: measured, not tested. |
| Requirements | What the unit must do | Not in a README. The README says what the unit does. |
| Decision log, research | Reasons | Not in a README. The README states the decision and can name the log. |
| Source | The truth | The README copies only the boundary. |

## Appendix A. Examples of boundary content

These lists are examples. Use the interface summary table for a unit of any kind.

| Kind of unit | Use it | Boundary |
| --- | --- | --- |
| Circuit board | Supply, connectors, buttons, lights, how to order | Pin table for each connector, supply rails and limits, buses and addresses, mounting, constraints on the firmware |
| Firmware | Build, download, expected behaviour, lights | Target board and version, pin use, messages, settings, states, timing |
| Program or library | Install, start, call | Function names with inputs, outputs and errors; commands; settings; file formats; ports |
| Mechanical part | Print or machine, assemble | Parts list, material and process, critical dimensions, mating parts, fasteners |
| Textile part | Wear, handle, wash limits | Pattern pieces, materials, sizes, positions of sensors and cables |
| Deployed service | Start, stop, restore | Services, hosts and ports, data locations, where the credentials are kept (not the values) |
| Dataset or model | Load, run | Schema, units, sample rate, labels, input and output shapes, limits of validity |

## Appendix B. Examples of caveats

| Caveat | Affects |
| --- | --- |
| **Safety.** The internal pull-up of the MCU pin can fire the output stage. | Firmware |
| A connector has the shape of a USB port but carries no USB signals. | Users, assembly |
| A function is not safe to call from an interrupt. | Software that calls the library |
| The header of a log file gives the nominal sample rate, not the measured rate. | Software that reads the file |
| A printed part needs supports removed from the latch before assembly. | Assembly |

## Appendix C. Review checklist

1. Does the first sentence tell a non-technical reader what the unit is?
2. Do `Describes` and `Checked against` name a version and a source?
3. Is each caveat of each child in the Caveats list, with `Affects:`?
4. Can a reader use the unit from "Use it" alone?
5. Can a reader connect to the unit from "Boundary" alone, with no source file open?
6. Does each detail table name its source and the basis of values that are not measured?
7. Is each fact in one README only?
8. Is there text about the past, the future or reasons? Remove it.
9. Is there text about internals that no reader outside the unit needs? Remove it or move it to "Inside".
10. Do all links point to a parent README, a child README or a file that this README owns?
11. Is each diagram Mermaid, and is each fact in it also in a table?
