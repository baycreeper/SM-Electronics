# Contributing

Record what changed, why it changed, and the design or test evidence for the change.

## Naming conventions

- Schematics: `schematic-v1.5.pdf` (increment the actual revision).
- Tune snapshots: `YYYY-MM-DD-description.msq`.
- Logs: `YYYY-MM-DD-test-description-01.mlg`.
- Test records: `YYYY-MM-DD-test-description.md`.
- CAD: preserve assembly dependencies and document intentional changes.

Keep previous revisions and original raw data. Do not commit credentials, personal information or unrelated files.

## Review checklist

- Link the affected drawing, tune, part or test.
- Describe what was and was not tested.
- Record unresolved issues and hardware dependencies.
- Run the [offline audit](software/README.md#offline-archive-check) when changing calibration exports.
- Preserve third-party notices and verify redistribution rights for external materials.

No repository-wide license has been added; third-party assets retain their original terms.
