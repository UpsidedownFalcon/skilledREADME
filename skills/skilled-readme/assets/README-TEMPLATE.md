<!--
README template. Standard: README-STANDARD.md.
Delete each comment and each section that has no content. Keep "Caveats": write "None." if there are none.
Keep the section order. Do not put numbers in headings.
-->

# <Name of the unit>

<One sentence: what the unit is and what it is for. No abbreviations. No part numbers.>

- **Describes:** <version of the unit: revision, version string, commit or date>
- **Checked against:** <source files>, <their commit or date>, <date of this check>. Not checked: <items, or "nothing">.

## Caveats

<!-- One line each. Safety caveats first. Include the caveats of each child that climb to this README. -->

- **Safety.** <Fact.> Affects: <readers or units>. Detail: <section of this README, or the README of the child unit>.
- <Fact.> Affects: <readers or units>. Detail: <where>.

## Use it

<!-- The shortest path to a result. Numbered steps for a procedure. A table for states. -->

1. <Step.>
2. <Step.>

| <Input or state> | <What the unit does> | <What you see> |
| --- | --- | --- |
| | | |

## How it fits

<!-- One diagram: this unit, its neighbours, its direct children. Label each line with what it carries. -->

```mermaid
flowchart LR
    N["Neighbour"]
    subgraph U["This unit"]
        A["Child A"] -->|"what it carries"| B["Child B"]
    end
    N <-->|"what it carries"| A
```

| Unit | What it is | Relation | Caveats | Described in |
| --- | --- | --- | --- | --- |
| <Child A> | <One line.> | <Connects to B / alternative to B / replaces B / made from B> | <Count, or "None"> | <This table / link to the child README> |

## Boundary

<!-- All that crosses into or out of the unit. One row for each interface. -->

| Interface | Direction | Carries | Specification | Connects to | Source |
| --- | --- | --- | --- | --- | --- |
| <Name> | <In / out / both> | <Signals, power, data, force> | <Levels, format, limits> | <Unit and interface on the other side> | `<file>` |

### <Interface name>

<!-- A detail table for each interface that needs one. Name the source. State the basis of each value that is not from the source or a measurement: datasheet, simulation, calculation, not tested. -->

| <Item> | <Value> | <Basis> |
| --- | --- | --- |
| | | |

Source: `<file>`.

### Shared boundaries

<!-- Parent READMEs only. A boundary that two or more children share: a protocol, a cable, a file format. -->

## Inside

<!-- For the reader who changes the unit. Names only: no links to files that can move. -->

| Path | Content |
| --- | --- |
| `<file or directory>` | <What it holds.> |

Decisions and constraints:

- <Decision. No reason.>

## Related

- Parent: [<name of the parent unit>](../README.md)
- <Name of a plan, requirements document, decision log or research document, and where it is.>
