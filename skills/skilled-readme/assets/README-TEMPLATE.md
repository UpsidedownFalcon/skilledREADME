<!--
README template. Standard: references/standard.md of the skilled-readme skill.
Delete each comment and each section with no content.
Keep the section order. No numbers in headings. Fragments in tables and bullets.
Hazards and warnings have no section: each is an alert in the section it applies to.
-->

# <Unit name>

<One natural sentence: what the unit is and what it is for. No abbreviations. No part numbers.>

**Commit:** `<hash>`, checked <YYYY-MM-DD>. <Version name, if one exists.> <Not checked: what and why.> <Not committed: `paths`.>

## At a glance

<!-- About six rows for the reader deciding whether this matters to them. Say what is not built or not included. -->

| Item | Value |
| --- | --- |
| Does | <what it does> |
| Size | <value and unit> |
| Connects to | <neighbours> |
| Needs | <supply, runtime, tools> |
| In this folder | <what you get> |
| Not included | <what a reader would assume is here> |

## Use it

<!-- Shortest path to a result. An alert goes before the step it applies to. -->

1. <Step.>

> [!CAUTION]
> <Hazard that applies to the next step.>

2. <Step.>

| <State or input> | <What the unit does> | <What you see> |
| --- | --- | --- |
| | | |

## How it fits

<!-- This unit, its neighbours, its direct children. Label each line with what it carries. -->

```mermaid
flowchart LR
    N["Neighbour"]
    subgraph U["This unit"]
        A["Child A"] -->|"what it carries"| B["Child B"]
    end
    N <-->|"what it carries"| A
```

| Unit | What it is | Relation | Hazards, warnings | Described in |
| --- | --- | --- | --- | --- |
| <Child A> | <fragment> | <connects to B / alternative to B / replaces B / made from B> | <**Each hazard in a few words.** Reader: N warnings (topics) / None> | <This table / link to child README> |

## Boundary

| Interface | Direction | Carries | Specification | Connects to | Source |
| --- | --- | --- | --- | --- | --- |
| <name> | <In / Out / Both> | <signals, power, data, force> | <levels, format, limits> | <unit and interface on the other side> | `<file>` |

### <Interface name>

| <Item> | <Value> | <Basis> |
| --- | --- | --- |
| | | |

> [!WARNING]
> <Warning about a row of the table above. Name the row.>

Source: `<file>`.

### Rules for <the other side>

<!-- Constraints this unit puts on others. Stable IDs if source files refer to them. -->

| ID | Rule |
| --- | --- |
| | |

### Shared boundaries

<!-- Parent READMEs only: what no single child defines. A protocol, a cable, a path through several units. -->

## Inside

| Path | Content |
| --- | --- |
| `<file or directory>` | <fragment> |

Decisions and constraints:

- <Decision. No reason.>

## Related

- Parent: [<parent unit>](../README.md)
- <Plan, requirements, decision log or research document, by name.>
