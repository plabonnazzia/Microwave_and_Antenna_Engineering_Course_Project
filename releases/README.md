# Consolidated Release 1.1.0

## Source Snapshot

Repository: `plabonnazzia/Microwave-and-Antenna-Engineering_Project`  
Base commit: `1764110c20c7cc2e952675a33e8e6100d212fe5c`

## Changes

- Validated material/frequency/geometry bounds and each macro override.
- Removed unused Ws from the rectangular source configuration.
- Decoded history literals for reliable discrete/waveguide port checks.
- Removed zero-width and threshold-only bandwidth reports.
- Added regression tests, CLI checks and Windows/Linux CI.
- Standardized technical documentation and geometry captions.
- Replaced the stale root manifest with on-demand release checksums.
- Retained all three native CST files and every original companion file without renaming, merging or deleting them.
- Preserved both E-shaped directories pending a CST-based comparison.

## Integrity Baselines

- `releases/baselines/native_files.original_release.sha256` preserves the original release baseline for historical reference.
- `releases/native_files.sha256` records the current archived snapshot across the same 137 native paths. The 13 differences between the original baseline and the current archived snapshot (6 newline-only, 6 database/cache, and 1 runtime-log difference) are documented in `releases/baselines/INTEGRITY_REPORT.md`.
- `releases/SHA256SUMS` is generated for the complete repository release and excludes itself and `.git`/Python caches. Regenerate it after any file change.

A checksum pass verifies byte-level equality with the recorded snapshot only; it does not establish CST validity or simulation performance.

No remote repository was modified by preparing this archive. The release contains no `.git` history, credentials, updater package or software installer.

## Newline Handling

`.gitattributes` disables automatic newline conversion to preserve native companion bytes and reproducible checksums across Windows/Linux. This does not change file content; it controls Git's future checkout/add behavior.
