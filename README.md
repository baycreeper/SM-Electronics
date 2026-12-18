<img src="docs/media/foothill-supermileage-logo.webp" alt="Foothill Supermileage" width="520">

# Supermileage Electronics

**Foothill High School · Shell Eco-marathon prototype**

Electrical design, engine management and instrumentation for Foothill Supermileage's fuel-efficiency vehicle. This repository documents the team's work on the power distribution and control systems, Speeduino ECU calibration, mechanical packaging and engine testing.

<img src="docs/media/electronics-assembly-top.webp" alt="Overhead view of the Speeduino ECU, relays and fuse block on the electronics assembly" width="720">

*Electronics assembly during development. [More project photos](docs/photos.md).*

## System overview

| Subsystem | Design work |
| --- | --- |
| Power distribution | Battery, switching, fusing and distribution |
| Driver controls | Control panel, indicators, horn and emergency-stop hardware |
| Engine management | Speeduino ECU and TunerStudio calibration for the prototype powertrain |
| Instrumentation | Engine operating data, calibration iterations and test logs |
| Packaging | Aluminum-extrusion frame, electronics enclosure and component mounts |

The project was developed around a Honda GX35 powertrain. The archived calibration files identify Speeduino 2025.01.6 (signature `speeduino 202501`); this does not establish the firmware or calibration currently installed on the vehicle.

## Engineering files

| Resource | Contents |
| --- | --- |
| [Electrical design](design/README.md) | Schematics, layout and parts list |
| [Wiring diagrams](design/schematics/README.md) | Four revisions; [v1.4](design/schematics/schematic-v1.4.pdf) is the highest-numbered archived drawing |
| [CAD](design/CAD/README.md) | Electronics enclosure, relay box, ECU enclosure and mounts |
| [Software and ECU tools](software/README.md) | Speeduino, TunerStudio and MegaLogViewer |
| [Tune history](software/tunerstudio/tunes/README.md) | Calibration snapshots from December 2025 through December 2026 |
| [Engine logs](software/tunerstudio/logs/README.md) | Recorded engine development tests |
| [Calibration tables](software/tunerstudio/tables/README.md) | VE and AFR exports |
| [Project documentation](docs/README.md) | Engineering records, photos and competition reference |

## Latest calibration

[December 18, 2026 tune](software/tunerstudio/tunes/2026-12-18-latest.msq) · [CurrentTune.msq](software/tunerstudio/tunes/CurrentTune.msq)

The files are identical copies of the latest tune supplied by the team. Previous exports remain available in the [calibration history](software/tunerstudio/tunes/README.md).

## Repository scope

This is a developing engineering archive, not a flashable firmware distribution or an approved as-built configuration. The saved tunes and drawings are records of development, not a certification that they are appropriate for another vehicle. See [project status](docs/project-status.md) for outstanding documentation.

Contributions and file conventions: [CONTRIBUTING.md](CONTRIBUTING.md).

Questions and design feedback: use the repository's issue tracker.
