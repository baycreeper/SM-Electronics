# ECU and software

Speeduino provides the ECU platform; TunerStudio is used for calibration and MegaLogViewer for analysis. This directory contains vehicle-specific exports rather than a bundled copy of the upstream firmware or tools.

| Tool | Purpose |
| --- | --- |
| [Speeduino](https://speeduino.com/) | ECU platform and documentation |
| [SpeedyLoader](https://speeduino.com/home/support/downloads) | Upstream firmware loader |
| [TunerStudio](https://tunerstudio.com/index.php/downloads) | ECU configuration and logging |
| [MegaLogViewer](https://www.efianalytics.com/MegaLogViewer/download/) | Offline log analysis |

All archived MSQ files identify Speeduino 2025.01.6 (`speeduino 202501`). Most were exported with TunerStudio MS Lite 3.3.01. One March archive identifies MegaLogViewer HD Ini Loader 4.5.33. This is file metadata, not verification of the installed firmware.

- [Tune history](tunerstudio/tunes/README.md)
- [Engine logs](tunerstudio/logs/README.md)
- [Calibration tables](tunerstudio/tables/README.md)
- [Firmware records](firmware/speeduino/README.md)
- [Project configuration records](tunerstudio/config/README.md)

## Offline archive check

From the repository root:

```sh
python3 tools/audit_calibration.py
python3 -m unittest discover -s tools
```

The audit checks XML structure, firmware metadata, table dimensions, finite numeric values and axis ordering. It does not alter files, connect to the ECU or validate engine safety. Use `--strict` to treat warnings as errors.

Before any approved hardware calibration session, record the matching ECU, firmware, tune and test plan. Keep the existing vehicle configuration and new exports as distinct records; don't load an archived tune solely because it is named "current."
