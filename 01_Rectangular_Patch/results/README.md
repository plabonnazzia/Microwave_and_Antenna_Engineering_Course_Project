# Exported Results Workspace

Use `raw/` for original exported CSVs, solver logs and run metadata; use `processed/` for derived plots and metrics. Internal CST data remains in the native companion `Result/` directories.

Numerical performance evaluation is the next project phase. An internal solver file may belong to an interrupted or diagnostic run, so attach a completed-run record before reporting a final result.

The Python analyzer expects `frequency_ghz,s11_db` columns. Preserve original exports when normalizing column names or units.
