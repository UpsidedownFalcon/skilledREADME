<!-- Example for the skilled-readme skill: the root README of a product with hardware, firmware and software. The project is fictional. All names, part numbers and values are invented. -->

# Greenhouse monitor

A box that measures the air and the soil in a greenhouse, opens a water valve when the soil is dry, and sends the measurements to a computer.

- **Describes:** commit `4c1e9a2` (branch `main`). Controller board revision B. Firmware version `gm-2.3.0`.
- **Checked against:** `electronics/controller/controller.kicad_pcb`, `firmware/src/protocol.h` and `tools/gmlog/cli.py` at commit `4c1e9a2`, 2026-03-02. Not checked: the supply current values.

## Caveats

- **Safety.** The valve output is on while the MCU (microcontroller) is in reset. Water flows until the firmware starts. Affects: firmware, all who apply power. Detail: Controller board README, "Valve output".
- **Safety.** Connector J3 (24 V valve supply) and connector J2 (3.3 V sensor pod) have the same shape. A sensor pod in J3 is destroyed. Affects: assembly, users. Detail: Controller board README, "Connectors".
- A sensor pod gives its first measurement 2 s after power-on. A read before that time gives zero. Affects: firmware. Detail: Sensor pod README, "Timing".
- The bus address of a sensor pod is fixed. Two pods cannot share one bus. Affects: firmware, hardware that connects more pods. Detail: Sensor pod README, "J1".
- The time in a log line is the time since power-on, not the time of day. Affects: software that reads the log. Detail: "Serial log format".
- `gmlog` overwrites an output file that exists. Affects: users. Detail: gmlog README, "Commands".
- The function `read_lines()` of `gmlog` blocks until a line arrives. Affects: software that calls the library. Detail: gmlog README, "Functions".

## Use it

1. Connect each sensor pod to J2A or J2B of the controller board.
2. Connect the valve to J3.
3. Make sure that the valve can open safely. Then connect the 24 V supply to J1.
4. Connect J4 to a computer with a USB-C cable.
5. On the computer, run `gmlog record --port <port> --out log.csv`.

| Light | State | Meaning |
| --- | --- | --- |
| Green | On | Supply is present |
| Blue | 1 flash each 5 s | One measurement sent |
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

| Unit | Quantity | What it is | Relation | Caveats | Described in |
| --- | --- | --- | --- | --- | --- |
| Controller board | 1 | Circuit board with the MCU, the valve driver and the connectors | Connects to the sensor pods, the valve, the supply and the computer | 2 | [Controller board README](electronics/controller/README.md) |
| Sensor pod | 2 | Circuit board with one air sensor and one soil probe input | Connects to the controller board | 2 | [Sensor pod README](electronics/sensor-pod/README.md) |
| Firmware | 1 | Program of the MCU: reads the pods, controls the valve, sends the log | Operates on the controller board. Sends the serial log to `gmlog`. | None | [Firmware README](firmware/README.md) |
| `gmlog` | 1 | Program for the computer: records the serial log to a file | Reads the serial log of the firmware | 2 | [gmlog README](tools/gmlog/README.md) |
| Enclosure | 1 | Printed box with a lid. Material: PETG. Two M3 screws hold the controller board. | Is made from `cad/enclosure.step` | None | This table |

The folders use different names for the same units:

| Unit | `electronics` | `firmware` | `cad` |
| --- | --- | --- | --- |
| Controller board | `controller` | `board_ctrl` | `pcb_main` |
| Sensor pod | `sensor-pod` | `pod` | `pcb_pod` |

## Boundary

| Interface | Direction | Carries | Specification | Connects to | Source |
| --- | --- | --- | --- | --- | --- |
| J1 | In | Supply | 24 V DC, 1 A maximum | 24 V supply | Controller board README |
| J3 | Out | Switched supply for the valve | 24 V DC, 0.5 A maximum | Water valve | Controller board README |
| J4 | Out | Serial log. Also the firmware download. | USB-C, USB serial device, 115200 baud | Computer | "Serial log format" below |
| Soil probe input | In | Resistance of the soil probe | 1 kΩ to 1 MΩ | Soil probe, 2 wires | Sensor pod README |

### Shared boundaries

#### Serial log format

The firmware sends one text line for each measurement. `gmlog` reads the lines. The fields have a comma between them. Each line ends with a line feed.

| Field | Type | Unit | Example |
| --- | --- | --- | --- |
| `t` | Unsigned integer | Milliseconds since power-on | `125000` |
| `pod` | `A` or `B` | - | `A` |
| `temp` | Decimal, 1 digit after the point | °C | `21.4` |
| `rh` | Integer, 0 to 100 | % relative humidity | `63` |
| `soil` | Integer, 0 to 1000 | 0 = dry, 1000 = in water | `412` |
| `valve` | `0` or `1` | 1 = open | `0` |

Example line: `125000,A,21.4,63,412,0`

Source: `firmware/src/protocol.h`. The file `tools/gmlog/protocol.py` is a copy that the script `tools/gen_protocol.py` makes. Change the header file, then run the script.

#### Sensor cable

| Item | Value | Basis |
| --- | --- | --- |
| Wires | 4, wired 1:1 | - |
| Length | 3 m maximum | Not tested above 3 m |
| Pinout | The pinout of J1 of the sensor pod | Sensor pod README |

## Inside

| Path | Content |
| --- | --- |
| `electronics` | One KiCad project for each board |
| `firmware` | Firmware project of the MCU |
| `tools/gmlog` | The `gmlog` program |
| `cad` | Enclosure model and 3D models of the boards |
| `docs` | Plan, requirements and decision log |

Decisions and constraints:

- One firmware image for all units. The firmware finds the pods at start.
- The log is text, not binary.
- The valve is closed when the soil value is above 300 and open when it is below 250.

## Related

- The plan is `docs/PLAN.md`. The decision log is `docs/DECISIONS.md`.
