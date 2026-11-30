# Microwave and Antenna Engineering

**Three parameterized microstrip antennas · CST Studio Suite 2019 · nominal 0.9 GHz target**

> **Project stage:** CAD modeling and simulation setup. Numerical performance evaluation is planned as the next phase.

## Overview

This repository contains rectangular, E-shaped and paper-referenced triple-slot microstrip antenna projects. Native CST files and companion data are stored with the corresponding design. Construction macros, geometry drawings, parameter tables and Python utilities support rebuilding and subsequent S11 analysis.

## Designs

| Project | Geometry | Focus |
|---|---|---|
| [01 — Rectangular Patch](01_Rectangular_Patch/) | Conventional patch | Reference geometry and feed matching |
| [02 — E-Shaped Patch](02_E_Shaped_Patch/) | Two edge-open slots | Three-arm radiator and slot loading |
| [03 — Triple-Slot Patch](03_Triple_Slot_Patch/) | Three enclosed slots | Central-slot lengths 75, 76.5 and 83.65 mm |

The nominal 0.9 GHz value is the design target. The different patch footprints represent a topology comparison rather than a controlled slot-only experiment.

## Geometry

### Rectangular patch
![Rectangular patch](01_Rectangular_Patch/figures/geometry.svg)

### E-shaped patch
![E-shaped patch](02_E_Shaped_Patch/figures/geometry.svg)

### Triple-slot patch
![Triple-slot patch](03_Triple_Slot_Patch/figures/geometry.svg)

## Repository Layout — 11 Top-Level Folders

```text
Microwave-and-Antenna-Engineering_Project/
├── 01_Rectangular_Patch/       # Native model, configuration, macro and drawing
├── 02_E_Shaped_Patch/          # E-shaped project and retained companion data
├── 03_Triple_Slot_Patch/       # Paper-referenced model and three presets
├── docs/                      # Technical report and simulation procedure
├── references/                # Paper citation and engineering references
├── templates/                 # Run records and results-summary forms
├── tools/                     # Geometry, S11, checks and release utilities
├── tests/                     # Automated regression tests
├── examples/                  # Input-format documentation
├── releases/                  # Native-file checksums and release notes
└── .github/                   # Continuous-integration workflow
```

## Start Here

### Open the existing model

1. Clone or download the entire repository.
2. Locate the selected `.cst` and its companion folder using the [native inventory](docs/NATIVE_PROJECTS.md).
3. Open the model in CST Studio Suite 2019 or a compatible licensed version.
4. Save a working copy before editing or running a solver.

Do not move or rename only one member of a native model pair. Both E-shaped companion directories are retained until a CST-based comparison establishes which data is needed.

### Rebuild from source

Run the selected `macros/build_antenna.mcs` **once in a new empty CST project**. Inspect geometry and source contacts before simulation. The generator creates geometry, materials, feed and monitors; mesh and solver evaluation are configured separately.

### Software checks

Python 3.9+ is sufficient for the standard-library tools:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
python tools/check_repository.py
python tools/release_checks.py --verify-native
```

CI runs the checks on Windows and Linux. Optional PDF generation requires `tools/requirements-report.txt`.

### Analyze S11 after simulation

Export magnitude in dB versus frequency in GHz using the columns `frequency_ghz,s11_db`:

```bash
python tools/analyze_s11.py path/to/s11.csv --out path/to/processed
```

The analyzer reports sample minima, positive-width threshold intervals and range-limited bands. A single threshold contact is not reported as a bandwidth. See [examples](examples/README.md).

## Simulation Plan

Use FR-4 with εr = 4.4, tanδ = 0.02, thickness 1.6 mm and 0.035 mm copper. The initial frequency search is 0.75–1.15 GHz with a 50 Ω reference. Record the feed definition, mesh, stopping criterion and completed-run status for every comparison.

The source paper and the current coordinate/feed definitions are documented in [technical notes](docs/TECHNICAL_REVIEW_AND_RECONSTRUCTION.md). The numerical configuration is explicit; exact equivalence between a changed feed and the paper's setup is not implied.

## Documentation

- [বাংলা শুরু করার নির্দেশনা](QUICK_START_BN.md)
- [Seven-section report](docs/REPORT.md)
- [Printable report](docs/TECHNICAL_REPORT.pdf)
- [CST setup](docs/CST_2019_SETUP.md)
- [Native project inventory](docs/NATIVE_PROJECTS.md)
- [Technical notes](docs/TECHNICAL_REVIEW_AND_RECONSTRUCTION.md)
- [Software test record](docs/TEST_STATUS.md)
- [Reference paper](references/README.md)
- [Release notes](releases/README.md)

## Archival Policy

This release retains the existing native `.cst`, `Model/`, `Result/` and `Temp/` content byte-for-byte. These are saved snapshots, not evidence that every stored run completed successfully. Keep the native pair together and test a fresh-clone reopen before relying on it as the sole archive. Solver license and version compatibility remain necessary for future simulation.

Checksums cover the preserved native snapshot. General file checksums are generated on demand with `python tools/release_checks.py --write-manifest`; regenerate them after changes instead of maintaining an obsolete root manifest.

## License

Original repository code and documentation use the [MIT License](LICENSE). Referenced publications and third-party materials retain their own rights. CST Studio Suite is not distributed with the project.
