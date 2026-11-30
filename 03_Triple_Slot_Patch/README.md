# Triple-Slot Microstrip Patch

![Geometry](figures/geometry.svg)

## Project Objective

The triple-slot geometry follows the dimensional study described in the reference paper. Three central-slot presets support comparison with fixed material and outer-slot dimensions.

## Geometry and Materials

| Parameter | Value |
|---|---:|
| `Wp` | 110 mm |
| `Lp` | 95 mm |
| `Wf` | 3 mm |
| `Lf` | 40 mm |
| `Ws` | 2 mm |
| `L` | 76.5 mm |
| `Lout` | 83 mm |
| `g` | 4 mm |
| `slotY` | 6 mm |
| `h` | 1.6 mm |
| `tCu` | 0.035 mm |
| `marginX` | 15 mm |
| `marginTop` | 30 mm |


FR-4 uses εr = 4.4, tanδ = 0.02 and h = 1.6 mm. Copper thickness is 0.035 mm with conductivity 5.8 × 10⁷ S/m. Dimensions are numerical design inputs; fabrication requires the selected laminate's material data.

Slot centers are x = 0 and ±(g + Ws). All three slots begin at y = slotY. The 4 mm gap is defined edge-to-edge. A full ground plane follows the 140 × 165 mm board footprint. These definitions complete the repository model where the paper does not give a full coordinate specification.

The construction macros use a discrete source, whereas the paper describes waveguide excitation. Feed definitions and reference planes must remain explicit when comparing numerical results.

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

## Central-Slot Study

| Preset macro | L (mm) |
|---|---:|
| `build_L75.mcs` | 75.0 |
| `build_L76p5.mcs` | 76.5 |
| `build_L83p65.mcs` | 83.65 |

Run presets in separate empty projects, or change L and rebuild between recorded runs. The macros do not create an automatic sweep task.

Paper-reported comparison values are tabulated in the technical notes, separately from the repository's future simulation outputs.
