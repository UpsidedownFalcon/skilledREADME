<!-- Example for the skilled-readme skill: the README of a hardware unit with no children. The project is fictional. All names, part numbers and values are invented. -->

# Sensor pod

A small circuit board that measures air temperature, humidity and how wet the soil is.

**Commit:** `4c1e9a2`, checked 2026-03-02. Board rev A, marked on the back. Not checked: timing values and addresses (copied from the datasheets).

## At a glance

| Item | Value |
| --- | --- |
| Measures | Air temperature and humidity (U1), soil probe resistance (U2) |
| Size | 30 × 18 mm, two M3 holes |
| Connects to | Controller board J2A or J2B, one soil probe |
| Supply | 3.0 to 3.6 V, 2 mA max, from the controller board |
| In this folder | KiCad project, assembly and fabrication files |
| Not included | Soil probe, sensor cable |

## Use it

1. Connect J1 to J2A or J2B of the controller board with a sensor cable.
2. Connect the two soil probe wires to J5, either way round.
3. Mount the pod above the soil. Keep the air sensor dry.

Order with `bom.csv`, `positions.csv` and the Gerber archive in this folder.

## How it fits

```mermaid
flowchart LR
    CTRL["Controller board<br/>J2A or J2B"]
    PROBE["Soil probe"]
    subgraph POD["Sensor pod"]
        J1["J1"]
        U1["U1<br/>air sensor"]
        U2["U2<br/>soil measurement"]
        J5["J5"]
        J1 <-->|"I2C, 3.3 V"| U1
        J1 <-->|"I2C"| U2
        J5 -->|"resistance"| U2
    end
    CTRL <-->|"sensor cable, 1:1"| J1
    PROBE -->|"2 wires"| J5
```

No child units.

## Boundary

| Interface | Direction | Carries | Specification | Connects to | Source |
| --- | --- | --- | --- | --- | --- |
| J1 | Both | I2C bus, supply | 3.3 V logic, 100 kHz, 4 pins, 2.54 mm pitch | Controller board J2A or J2B | `sensor-pod.kicad_pcb` |
| J5 | In | Soil probe resistance | 1 kΩ to 1 MΩ, 2-pin screw terminal | Soil probe | `sensor-pod.kicad_pcb` |
| Board outline | - | - | 30 × 18 mm, two M3 holes 24 mm apart | Pod holder of the enclosure | `sensor-pod.kicad_pcb` |

### J1

Direction as the pod sees it.

| Pin | Net | Direction | Detail |
| --- | --- | --- | --- |
| 1 | `+3V3` | In | 3.0 to 3.6 V, 2 mA max (datasheet) |
| 2 | `GND` | - | - |
| 3 | `SDA` | Both | I2C data, 4.7 kΩ pull-up on the pod |
| 4 | `SCL` | In | I2C clock, 4.7 kΩ pull-up on the pod |

| Device | I2C address |
| --- | --- |
| U1, air sensor TH20 | 0x38 |
| U2, converter AD11 | 0x48 |

> [!WARNING]
> Both addresses are fixed. Two pods cannot share one bus: each pod needs its own bus on the controller.

J2A and J2B of the controller board have this pinout. **The pull-ups are on the pod, not on the controller board.**

Source: `sensor-pod.kicad_pcb`. Addresses: datasheets TH20 (TH-DS-014 rev 3) and AD11 (AD-0077 rev 1), in `libs/datasheets`.

### Timing

| Item | Value | Basis |
| --- | --- | --- |
| Power-on to first valid reading | 2 s | Datasheet |
| One air measurement | 80 ms | Datasheet |
| Shortest interval between readings | 1 s | Not tested below 1 s |

Source: datasheet TH20 (TH-DS-014 rev 3), in `libs/datasheets`.

> [!WARNING]
> A read in the first 2 s returns zero, not an error.

## Inside

| Path | Content |
| --- | --- |
| `sensor-pod.kicad_pro`, `.kicad_sch`, `.kicad_pcb` | KiCad project, schematic, layout |
| `libs` | Symbols, footprints, datasheets |
| `bom.csv`, `positions.csv`, Gerber archive | Assembly and fabrication files |

Decisions and constraints:

- The soil measurement uses alternating current.

## Related

- Parent: [Greenhouse monitor](../../README.md). It has the sensor cable and the serial log format.
