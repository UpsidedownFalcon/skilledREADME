<!-- Example for the skilled-readme skill: the README of a software unit with no children. The project is fictional. All names and values are invented. -->

# gmlog

A program for a computer that records the measurements of the greenhouse monitor to a file.

- **Describes:** version `1.4.0`, commit `4c1e9a2` (branch `main`).
- **Checked against:** `cli.py`, `reader.py` and `protocol.py` at commit `4c1e9a2`, 2026-03-02. Not checked: operation on macOS.

## Caveats

- `gmlog record` overwrites an output file that exists. It does not ask. Affects: users. Detail: "Commands".
- The column `t` is the time since power-on of the monitor, not the time of day. Affects: software that reads the output file. Detail: "Output file".
- `read_lines()` blocks until a line arrives. Affects: software that calls the library from a user-interface thread. Detail: "Functions".

## Use it

1. Install Python 3.10 or later.
2. In this folder, run `pip install .`
3. Connect the greenhouse monitor with a USB-C cable.
4. Run `gmlog ports`. It lists the serial ports.
5. Run `gmlog record --port <port> --out log.csv`.
6. To stop, push Ctrl+C. The file is complete after each line.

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
    CLI -->|"one row for each line"| FILE
    APP -->|"import gmlog"| LIB
```

`gmlog` has no child units.

## Boundary

| Interface | Direction | Carries | Specification | Connects to | Source |
| --- | --- | --- | --- | --- | --- |
| Serial port | In | Serial log of the firmware | 115200 baud, text lines | Greenhouse monitor J4 | The "Serial log format" section of the Greenhouse monitor README |
| Commands | In | What the user wants | "Commands" below | The user | `cli.py` |
| Output file | Out | Measurements | "Output file" below | Programs that read CSV | `cli.py` |
| Functions | Both | Measurements as Python objects | "Functions" below | Programs that import `gmlog` | `reader.py` |

### Commands

| Command | Arguments | Result | Exit code |
| --- | --- | --- | --- |
| `gmlog ports` | None | Prints one serial port on each line | 0 |
| `gmlog record` | `--port <port>` (necessary), `--out <file>` (necessary), `--seconds <n>` (optional: stop after n seconds) | Writes the output file. Overwrites a file that exists. | 0 = stopped by the user or by `--seconds`. 2 = the port does not open. |
| `gmlog check` | `--in <file>` | Prints the number of rows and the number of lines that are not valid | 0 = all lines valid. 1 = one or more lines not valid. |

Source: `cli.py`.

### Output file

The file is CSV with a header row. The encoding is UTF-8. The columns are the fields of the serial log, in the same order and with the same units: `t`, `pod`, `temp`, `rh`, `soil`, `valve`.

`gmlog` drops a line that is not valid and prints a warning.

### Functions

| Function | Inputs | Output | Errors |
| --- | --- | --- | --- |
| `gmlog.list_ports()` | None | List of port names (`str`) | None |
| `gmlog.read_lines(port, timeout_s=None)` | `port`: port name. `timeout_s`: seconds, or `None` to wait with no limit. | Iterator of `Measurement` | `PortError` if the port does not open. `TimeoutError` after `timeout_s` with no line. |
| `gmlog.parse_line(text)` | One line of the serial log | `Measurement` | `ValueError` if the line is not valid |

`Measurement` has the attributes `t` (`int`, ms), `pod` (`str`), `temp` (`float`, °C), `rh` (`int`, %), `soil` (`int`), `valve` (`bool`).

Source: `reader.py`.

## Inside

| Path | Content |
| --- | --- |
| `cli.py` | The commands |
| `reader.py` | Serial port and the functions |
| `protocol.py` | Field definitions. A copy: the source is the firmware header file that the Greenhouse monitor README names. |
| `tests` | Tests. Run `pytest`. |

Decisions and constraints:

- The only dependency is `pyserial`.
- `gmlog` does not change the measurements. It writes what the firmware sends.

## Related

- Parent: [Greenhouse monitor](../../README.md). It has the serial log format.
