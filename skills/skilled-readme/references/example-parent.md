<!-- Example for the skilled-readme skill: the root README of a product with hardware, firmware and software. The project is fictional. All names, part numbers and values are invented. -->

# Greenhouse monitor

A box that measures the air and soil in a greenhouse, waters the plants when the soil is dry, and sends its measurements to a computer.

**Commit:** `4c1e9a2`, checked 2026-03-02. Controller board rev B, firmware `gm-2.3.0`. Not checked: enclosure model (no CAD tool), supply currents (from datasheets).

## At a glance

| Item | Value |
| --- | --- |
| Measures | Air temperature, humidity, soil wetness. 2 sensor pods. |
| Controls | One 24 V water valve, 0.5 A max |
| Output | Text log over USB, one line per measurement |
| Supply | 24 V DC, 1 A |
| In this repo | Board designs, firmware, PC logger, enclosure |
| Not included | Valve, soil probes, 24 V supply |

## Use it

1. Plug each sensor pod into J2A or J2B of the controller board.
2. Connect the valve to J3.

> [!CAUTION]
> The valve opens when power is applied and stays open until the firmware starts. Make sure water can flow safely.

3. Connect 24 V to J1.
4. Connect J4 to a computer with a USB-C cable.
5. Run `gmlog record --port <port> --out log.csv`.

| Light | State | Meaning |
| --- | --- | --- |
| Green | On | Supply present |
| Blue | 1 flash per 5 s | One measurement sent |
| Red | On | No sensor pod answers |

## How it fits

```mermaid
flowchart LR
    PSU["24 V supply"]
    VALVE["Water valve"]
    PC["Computer"]
    subgraph GM["Greenhouse monitor"]
        CTRL["Controller board<br/>with firmware"]
        POD["Sensor pod × 2"]
        BOX["Enclosure"]
        POD <-->|"sensor cable: I2C, 3.3 V"| CTRL
    end
    LOG["gmlog<br/>runs on the computer"]
    PSU -->|"J1: 24 V"| CTRL
    CTRL -->|"J3: 24 V switched"| VALVE
    CTRL -->|"J4: serial log on USB"| PC
    PC --- LOG
```

| Unit | Quantity | What it is | Relation | Hazards, warnings | Described in |
| --- | --- | --- | --- | --- | --- |
| Controller board | 1 | Board with the MCU, valve driver and connectors | Connects to pods, valve, supply, computer | **Valve open during reset. J3 (24 V) and J2 (3.3 V) are the same shape.** | [Controller board](electronics/controller/README.md) |
| Sensor pod | 2 | Board with one air sensor and one soil probe input | Connects to the controller board | Firmware: 2 warnings (first reading, fixed bus address) | [Sensor pod](electronics/sensor-pod/README.md) |
| Firmware | 1 | Reads the pods, controls the valve, sends the log | Runs on the controller board. Sends the log to `gmlog`. | None | [Firmware](firmware/README.md) |
| `gmlog` | 1 | PC program that records the log to a file | Reads the firmware's serial log | **`record` overwrites files.** Callers: 2 warnings (log time, blocking read) | [gmlog](tools/gmlog/README.md) |
| Enclosure | 1 | Printed PETG box with lid. Two M3 screws hold the controller board. | Made from `cad/enclosure.step` | None | This table |

Folder names differ:

| Unit | `electronics` | `firmware` | `cad` |
| --- | --- | --- | --- |
| Controller board | `controller` | `board_ctrl` | `pcb_main` |
| Sensor pod | `sensor-pod` | `pod` | `pcb_pod` |

## Boundary

| Interface | Direction | Carries | Specification | Connects to | Source |
| --- | --- | --- | --- | --- | --- |
| J1 | In | Supply | 24 V DC, 1 A max | 24 V supply | Controller board README |
| J3 | Out | Switched valve supply | 24 V DC, 0.5 A max | Water valve | Controller board README |
| J4 | Out | Serial log, firmware download | USB-C, USB serial, 115200 baud | Computer | "Serial log format" |
| Soil probe input | In | Probe resistance | 1 kΩ to 1 MΩ | Soil probe, 2 wires | Sensor pod README |

### Shared boundaries

#### Serial log format

The firmware sends one text line per measurement and `gmlog` reads it. Fields are comma-separated. Each line ends with a line feed.

| Field | Type | Unit | Example |
| --- | --- | --- | --- |
| `t` | Unsigned integer | ms since power-on | `125000` |
| `pod` | `A` or `B` | - | `A` |
| `temp` | Decimal, 1 digit after the point | °C | `21.4` |
| `rh` | Integer, 0 to 100 | % relative humidity | `63` |
| `soil` | Integer, 0 to 1000 | 0 = dry, 1000 = in water | `412` |
| `valve` | `0` or `1` | 1 = open | `0` |

> [!WARNING]
> `t` counts from power-on. It is not the time of day.

Example line: `125000,A,21.4,63,412,0`

Source: `firmware/src/protocol.h`. `tools/gmlog/protocol.py` is a copy made by `tools/gen_protocol.py`: change the header, then run the script.

#### Sensor cable

| Item | Value | Basis |
| --- | --- | --- |
| Wires | 4, wired 1:1 | - |
| Length | 3 m max | Not tested above 3 m |
| Pinout | Same as J1 of the sensor pod | Sensor pod README |

## Inside

| Path | Content |
| --- | --- |
| `electronics` | One KiCad project per board |
| `firmware` | MCU firmware project |
| `tools/gmlog` | The `gmlog` program |
| `cad` | Enclosure model, 3D models of the boards |
| `docs` | Plan, requirements, decision log |

Decisions and constraints:

- One firmware image for all units. It finds the pods at start.
- The log is text, not binary.
- The valve opens when soil is below 250 and closes above 300.

## Related

- Plan: `docs/PLAN.md`. Decision log: `docs/DECISIONS.md`.
