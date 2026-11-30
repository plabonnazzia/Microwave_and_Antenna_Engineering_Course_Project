# Methodology

1. Store geometry/material inputs as named parameters and generate history-based macros and SVG drawings.
2. Retain native CST projects together with all existing companion files.
3. Validate geometry bounds, materials, frequency range and each overridden slot length before generating a macro.
4. Inspect the feed contacts and mesh in a working CST copy.
5. Complete numerical sweeps and convergence checks in the next phase.
6. Export S11 and farfield data with the associated run record.
7. Process results using tested CSV analysis tools and compare configurations with consistent reference planes.

Editing a JSON file does not update an existing native project automatically. Record the native or regenerated revision used for every run.
