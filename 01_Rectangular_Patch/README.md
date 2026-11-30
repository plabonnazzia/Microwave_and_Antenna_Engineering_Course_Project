# Rectangular Microstrip Patch

![Geometry](figures/geometry.svg)

## Project Objective

A conventional rectangular patch provides the reference geometry for the sub-GHz design study. Initial dimensions follow the transmission-line approximation.

## Geometry and Materials

| Parameter | Value |
|---|---:|
| `Wp` | 101.36 mm |
| `Lp` | 79.216 mm |
| `Wf` | 3 mm |
| `Lf` | 30 mm |
| `h` | 1.6 mm |
| `tCu` | 0.035 mm |
| `marginX` | 15 mm |
| `marginTop` | 15 mm |


FR-4 uses εr = 4.4, tanδ = 0.02 and h = 1.6 mm. Copper thickness is 0.035 mm with conductivity 5.8 × 10⁷ S/m. Dimensions are numerical design inputs; fabrication requires the selected laminate's material data.

The starting estimate uses W = c/(2f₀) × √(2/(εr+1)) with effective permittivity and fringing-length correction. Direct edge feeding still requires input-matching evaluation; feed-line width alone does not set the patch input impedance.

## Coordinate and Feed Definition

The patch occupies x = −Wp/2…Wp/2, y = 0…Lp. FR-4 spans z = 0…h, bottom copper z = −tCu…0 and top copper z = h…h+tCu. The feed extends to y = −Lf and is joined to the patch.

A 50 Ω discrete source connects (0, −Lf + 1, 0) to (0, −Lf + 1, h). It lies 1 mm inside the board edge and leaves a 1 mm feed tail. This is a lumped simulation feed rather than a physical SMA launch.

## Open or Rebuild

1. Open the saved `.cst` file with its matching companion directory alongside it. See [native project inventory](../docs/NATIVE_PROJECTS.md).
2. Save a working copy before editing the archived model.
3. To rebuild geometry instead, run `macros/build_antenna.mcs` once in a **new empty** CST high-frequency 3D project.
4. Inspect feed contacts and the mesh before solving. The initial search range is 0.75–1.15 GHz.
5. Record numerical outputs using the [evaluation plan](../docs/04_Results/results.md).

## Files

- `config/`: source geometry, material parameters and CSV table.
- `macros/`: history-based construction code.
- `figures/`: dimensioned SVG schematic.
- `models/`: model-storage notes; saved native files may be at project-folder level.
- `results/`: workspace for exported CSVs, plots and run records.
- Native companion folders retain existing model and solver files.

The JSON configuration, generator and saved native project are distinct artifacts. Editing JSON does not automatically change a saved CST project. Rebuild deliberately and record the revision used.
