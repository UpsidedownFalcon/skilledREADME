<!-- Example for the skilled-readme skill: the README of a software unit with no children. The project is fictional. All names and values are invented. -->

# gmlog

A program that saves the greenhouse monitor's measurements to a file on your computer.

**Commit:** `4c1e9a2`, checked 2026-03-02. Version `1.4.0`. Not checked: macOS.

## At a glance

| Item | Value |
| --- | --- |
| Does | Records the monitor's serial log to CSV. Also usable as a Python library. |
| Needs | Python 3.10 or later, `pyserial`, a USB-C cable |
| Runs on | Linux and Windows. macOS not tested. |
| Input | Serial log, 115200 baud |
| Output | CSV, one row per measurement |
| Not included | Plotting, live display |

## Use it

1. In this folder, run `pip install .`
2. Connect the greenhouse monitor with a USB-C cable.
3. Run `gmlog ports` to list the serial ports.

> [!CAUTION]
> The next command replaces `log.csv` if it exists.

4. Run `gmlog record --port <port> --out log.csv`.
5. Press Ctrl+C to stop. The file is complete after each line.

## How it fits

```mermaid
flowchart LR
    GM["Greenhouse monitor<br/>firmware"]
    FILE["CSV file"]
    APP["Your program"]
    subgraph GMLOG["gmlog"]
        CLI["Commands"]
        LIB["Functions"]
        CLI --> LIB
    end
    GM -->|"serial log, USB"| LIB
    CLI -->|"one row per line"| FILE
    APP -->|"import gmlog"| LIB
```

No child units.

## Boundary

| Interface | Direction | Carries | Specification | Connects to | Source |
| --- | --- | --- | --- | --- | --- |
| Serial port | In | Firmware's serial log | 115200 baud, text lines | Greenhouse monitor J4 | "Serial log format" in the Greenhouse monitor README |
| Commands | In | What the user wants | "Commands" | The user | `cli.py` |
| Output file | Out | Measurements | "Output file" | Programs that read CSV | `cli.py` |
| Functions | Both | Measurements as Python objects | "Functions" | Programs that import `gmlog` | `reader.py` |

### Commands

| Command | Arguments | Result | Exit code |
| --- | --- | --- | --- |
| `gmlog ports` | None | One serial port per line | 0 |
| `gmlog record` | `--port <port>`, `--out <file>`, optional `--seconds <n>` | Writes the output file, replacing any existing file | 0 = stopped by user or `--seconds`. 2 = port does not open. |
| `gmlog check` | `--in <file>` | Row count and count of invalid lines | 0 = all valid. 1 = some invalid. |

Source: `cli.py`.

### Output file

CSV with a header row, UTF-8. Columns are the serial log fields in the same order and units: `t`, `pod`, `temp`, `rh`, `soil`, `valve`. An invalid line is dropped with a warning on the console.

> [!WARNING]
> `t` is milliseconds since the monitor powered on. It is not the time of day.

Source: `cli.py`, `protocol.py`.

### Functions

| Function | Inputs | Output | Errors |
| --- | --- | --- | --- |
| `gmlog.list_ports()` | None | List of port names (`str`) | None |
| `gmlog.read_lines(port, timeout_s=None)` | `port`: port name. `timeout_s`: seconds, or `None` for no limit. | Iterator of `Measurement` | `PortError`: port does not open. `TimeoutError`: no line within `timeout_s`. |
| `gmlog.parse_line(text)` | One serial log line | `Measurement` | `ValueError`: invalid line |

> [!WARNING]
> `read_lines()` blocks until a line arrives. Do not call it from a user-interface thread without `timeout_s`.

`Measurement` attributes: `t` (`int`, ms), `pod` (`str`), `temp` (`float`, °C), `rh` (`int`, %), `soil` (`int`), `valve` (`bool`).

Source: `reader.py`.

## Inside

| Path | Content |
| --- | --- |
| `cli.py` | The commands |
| `reader.py` | Serial port and the functions |
| `protocol.py` | Field definitions. A copy: the source is the firmware header named in the Greenhouse monitor README. |
| `tests` | Tests. Run `pytest`. |

Decisions and constraints:

- The only dependency is `pyserial`.
- `gmlog` writes what the firmware sends, unchanged.

## Related

- Parent: [Greenhouse monitor](../../README.md). It has the serial log format.
