# G-code Inspector

Read common G0/G1 motion commands from a 3D-printer G-code file and summarize travel, positive extrusion, layers and a feed-rate-based time estimate without controlling hardware.

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-standard%20library-16A34A) ![License](https://img.shields.io/badge/license-MIT-8B5CF6)

<img src="assets/preview.svg" alt="G-code Inspector animated workflow illustration" width="100%">

## Features

- Parses G0/G1 moves, G20/G21 units and G90/G91 coordinate modes.
- Tracks M82/M83 absolute or relative extrusion.
- Estimates positive filament length, XYZ travel and move time from feed rates.
- Counts common layer comments and reports moves with missing feed rates.
- Reads files only; never connects to or controls a printer.

## Quick start

Python 3.10+; no third-party runtime packages.

```bash
python3 main.py sample.gcode --json
python3 -m unittest discover -s tests -v
```

## Example output

```text
Layers: 120
Extruded filament: 8,420.0 mm
XYZ travel: 18,250.4 mm
Estimated move time: 01:42:18
```

## Notes

Time is an estimate based on commanded linear feed rates. Acceleration, firmware planning, heating and pauses are not simulated, so actual print time will differ.

## Project layout

- `main.py` — application and command-line interface
- `tests/test_main.py` — automated regression tests
- `assets/preview.svg` — animated README illustration

## Contributing

Add regression tests for edge cases, keep the tool dependency-free, and document changes to command syntax or output fields.

## License

MIT. See [LICENSE](LICENSE).
