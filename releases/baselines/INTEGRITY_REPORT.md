# Native Baseline Integrity Report

This report records the **13 byte-level differences** between the original release baseline (`releases/baselines/native_files.original_release.sha256`, 137 paths) and the current archived snapshot (`releases/native_files.sha256`, same 137 paths) at commit `d744381`.

No native CST, `Model/`, `Result/`, or `Temp/` files were modified when refreshing the active baseline.

## Summary of the 13 Differences

The 13 differing files fall into three distinct categories (they are **not** all newline conversions):

### 1. Newline-only differences (6 files)
- `02_E_Shaped_Patch/E_Shaped_Patch - Copy/Model/3D/Model.dsn`
- `02_E_Shaped_Patch/E_Shaped_Patch - Copy/Model/desettings.ini`
- `02_E_Shaped_Patch/E_Shaped_Patch - Copy/Result/Model.res`
- `03_Triple_Slot_Patch/TripleSlot_Antenna/Model/3D/Model.dsn`
- `03_Triple_Slot_Patch/TripleSlot_Antenna/Model/desettings.ini`
- `03_Triple_Slot_Patch/TripleSlot_Antenna/Result/Model.res`

### 2. Database / cache differences (6 files)
- `02_E_Shaped_Patch/E_Shaped_Patch - Copy/Result/DS/db.parmap`
- `02_E_Shaped_Patch/E_Shaped_Patch - Copy/Result/Storage.sdb`
- `02_E_Shaped_Patch/E_Shaped_Patch - Copy/Result/db.parmap`
- `03_Triple_Slot_Patch/TripleSlot_Antenna/Result/DS/db.parmap`
- `03_Triple_Slot_Patch/TripleSlot_Antenna/Result/Storage.sdb`
- `03_Triple_Slot_Patch/TripleSlot_Antenna/Result/db.parmap`

### 3. Runtime-log difference (1 file)
- `03_Triple_Slot_Patch/TripleSlot_Antenna/Temp/resourceusage.sconf`

## Verification Scope

- `releases/baselines/native_files.original_release.sha256` preserves the original release baseline for historical comparison.
- `releases/native_files.sha256` reflects the current archived repository bytes for the same 137 paths.
- A passing checksum verifies byte-level integrity against the recorded snapshot only; it does **not** establish CST project validity, solver convergence, or antenna simulation performance.
