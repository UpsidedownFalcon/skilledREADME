<!-- Example for the skilled-readme skill: the README of a hardware unit with no children. The project is fictional. All names, part numbers and values are invented. -->

# Sensor pod

A small circuit board that measures the temperature and the humidity of the air and the wetness of the soil.

- **Describes:** revision A of the board, commit `4c1e9a2` (branch `main`). The revision letter is on the back of the board.
- **Checked against:** `sensor-pod.kicad_pcb` (pads of J1, J5, U1) and `bom.csv` at commit `4c1e9a2`, 2026-03-02. Not checked: the values in "Timing".

## Caveats

- The pod gives its first measurement 2 s after power-on. A read before that time gives zero. Affects: firmware. Detail: "Timing".
- The bus address of the pod is fixed. Two pods cannot share one bus. Affects: firmware, hardware that connects more pods. Detail: "J1".

## Use it

1. Connect J1 of the pod to J2A or J2B of the controller board with a sensor cable.
2. Connect the two wires of the soil probe to J5. The polarity has no effect.
3. Put the pod above the soil. The air sensor must stay dry.

To order the board, use `bom.csv`, `positions.csv` and the Gerber archive in this folder.

## How it fits

```mermaid
flowchart LR
    CTRL["Controller board<br/>J2A or J2B"]
    PROBE["Soil probe"]
    subgraph POD["Sensor pod"]
        J1["J1"]
        U1["U1<br/>air sensor"]
        ADC["U2<br/>soil measurement"]
        J5["J5"]
        J1 <-->|"I2C, 3.3 V"| U1
        J1 <-->|"I2C"| ADC
        J5 -->|"resistance"| ADC
    end
    CTRL <-->|"sensor cable, 1:1"| J1
    PROBE -->|"2 wires"| J5
```

The pod has no child units.

## Boundary

| Interface | Direction | Carries | Specification | Connects to | Source |
| --- | --- | --- | --- | --- | --- |
| J1 | Both | I2C bus, supply | 3.3 V logic, 100 kHz, 4 pins, 2.54 mm pitch | Controller board J2A or J2B | `sensor-pod.kicad_pcb` |
| J5 | In | Resistance of the soil probe | 1 kΩ to 1 MΩ, 2 pins, screw terminal | Soil probe | `sensor-pod.kicad_pcb` |
| Board outline | - | - | 30 mm × 18 mm. Two M3 holes, 24 mm apart. | Pod holder of the enclosure | `sensor-pod.kicad_pcb` |

### J1

The direction is as the pod sees it.

| Pin | Net | Direction | Detail |
| --- | --- | --- | --- |
| 1 | `+3V3` | In | Supply. 3.0 V to 3.6 V. 2 mA maximum. Basis: datasheet. |
| 2 | `GND` | - | - |
| 3 | `SDA` | Both | I2C data. 4.7 kΩ pull-up on the pod. |
| 4 | `SCL` | In | I2C clock. 4.7 kΩ pull-up on the pod. |

| Device | I2C address | Detail |
| --- | --- | --- |
| U1, air sensor TH20 | 0x38 | Fixed |
| U2, converter AD11 | 0x48 | Fixed |

J2A and J2B of the controller board have this pinout.

Source: `sensor-pod.kicad_pcb`. Addresses: datasheets TH20 (document TH-DS-014, revision 3) and AD11 (document AD-0077, revision 1), in `libs/datasheets`.

### Timing

| Item | Value | Basis |
| --- | --- | --- |
| Time from power-on to the first measurement | 2 s | Datasheet |
| Time for one air measurement | 80 ms | Datasheet |
| Shortest interval between two measurements | 1 s | Not tested below 1 s |

## Inside

| Path | Content |
| --- | --- |
| `sensor-pod.kicad_pro`, `.kicad_sch`, `.kicad_pcb` | KiCad project, schematic and layout |
| `libs` | Symbols, footprints and datasheets |
| `bom.csv`, `positions.csv`, Gerber archive | Assembly and fabrication files |

Decisions and constraints:

- The pull-up resistors of the bus are on the pod, not on the controller board.
- The soil measurement uses alternating current.

## Related

- Parent: [Greenhouse monitor](../../README.md). It has the sensor cable and the serial log format.
