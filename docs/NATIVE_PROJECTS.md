# Native Project Inventory

| Design | Native file | Matching companion directory |
|---|---|---|
| Rectangular | `01_Rectangular_Patch/Rectangular_Patch.cst` | `01_Rectangular_Patch/Rectangular_Patch/` |
| E-shaped | `02_E_Shaped_Patch/E_Shaped_Patch - Copy.cst` | `02_E_Shaped_Patch/E_Shaped_Patch - Copy/` |
| Triple-slot | `03_Triple_Slot_Patch/TripleSlot_Antenna.cst` | `03_Triple_Slot_Patch/TripleSlot_Antenna/` |

## Additional E-shaped directory

`02_E_Shaped_Patch/E_Shaped_Patch/` is retained. There is no corresponding `E_Shaped_Patch.cst` in this snapshot. Its role cannot be determined from its filename alone, so it has not been deleted, merged or renamed.

Before consolidation, preserve a backup, open the valid native pair in CST, inspect required model/results paths and compare the two trees. Prefer CST's own Save As/archive workflow and verify the result from a separate directory. Retaining both directories is deliberate archival protection, not an assertion that they are identical.

## Integrity and rerunning

- `releases/baselines/native_files.original_release.sha256` preserves the original release baseline for historical comparison.
- `releases/native_files.sha256` records the current archived snapshot across the same 137 native files and companion paths. See `releases/baselines/INTEGRITY_REPORT.md` for the 13 documented differences between the original baseline and the current archived snapshot.

Run `python tools/release_checks.py --verify-native` to check preservation against the current archived snapshot. A changed file after a deliberate simulation is expected to fail the snapshot check; preserve a new version before regenerating its baseline.

A checksum pass verifies byte equality only; it does not establish CST validity or simulation performance. A licensed CST installation and a fresh-clone reopen test are needed to establish practical restorability.
