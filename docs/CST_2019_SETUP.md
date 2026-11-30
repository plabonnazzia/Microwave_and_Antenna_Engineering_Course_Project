# CST Studio Suite 2019 — Setup and Execution

## 1. Project and macro scope

Start a new high-frequency 3D project using the time-domain solver and mm/GHz units. Each macro uses parameterized history operations. It creates FR-4, finite-conductivity copper, a full ground plane, patch/feed geometry, open-add-space boundaries, one 50 Ω discrete port and farfield monitors. It does not save a project or start a solver.

Run once in an empty project. A partial macro failure may leave solids/history behind; diagnose the failing command or start a fresh project rather than rerunning blindly. Check the generated commands against the native model and your installed CST version. If a command differs, use the local CST VBA Help/History List to record the equivalent operation. Successful construction and completed performance validation are separate checks.

## 2. Geometry and source checks

- Verify no air gap between the feed and patch after Boolean union.
- Verify slots remove top copper only, not FR-4 or ground.
- Inspect the ground plane with the substrate hidden.
- Confirm port P1 = (0, −Lf + 1, 0) touches the ground upper surface and P2 = (0, −Lf + 1, h) touches the feed underside.
- Confirm only one excitation exists: do not retain the old waveguide port.
- The source is 1 mm inside the board and leaves a 1 mm feed tail. This differs from a waveguide board-edge reference plane.
- This is an idealized lumped/discrete source, not an SMA launch. Sensitivity to source position, local mesh and feed reference must be investigated.

## 3. Initial mesh on an 8 GB system

Use a hexahedral mesh and inspect statistics before solving. A **preliminary**, not converged, global starting point is 10 cells/wavelength, 10 cells per maximum model-box edge, and a minimum-cell fraction of 10. The latter is an inverse-size control; inspect its meaning in your CST help before changing it further.

Do not use a single cell count as a memory guarantee. Material treatment, local refinement, monitors, boundary padding and solver options all matter. Thin finite copper can drive excessive refinement. If evaluating PEC as a memory-saving diagnostic, make a separate clearly named project and do not report its efficiency as finite-copper performance.

Refine locally across the 2–3 mm slots and feed, ideally several cells across each width, and verify the thin copper treatment. Do not force an enormous uniform volume mesh merely to resolve 0.035 mm metal. Check mesh lines on each conductor and port contact.

Initially disable adaptive refinement to measure resource requirements. After a stable first run, compare deliberate refinements and port-region resolution. A coarse run is not a publishable final result.

## 4. Solver and monitors

- Requested frequency sweep: **0.75–1.15 GHz** to search beyond the paper's narrow band. Expand further if a minimum is outside the range; document the change.
- S-parameter reference: **50 Ω**. Verify normalization in the solver UI. The discrete port requests 50 Ω, but the terminal response must still be checked.
- Initial transient stopping criterion: **−50 dB**; tighten and compare if investigating a deep dip. This setting is not an S11 pass criterion.
- Farfield monitor for ordinary/E patch: 0.9 GHz. Triple-slot monitors: 0.9, 0.905, 0.94, 1.04 and 1.10 GHz.
- Add a monitor at the actual resonance and rerun if necessary. A 0.9 GHz monitor is not evidence that the antenna resonates there.
- Open-add-space boundaries: inspect actual air clearance and vary it in a sensitivity study.

## 5. Completion and evidence

Record solver completion, warnings, mesh dimensions/cells, stopping criterion, elapsed time, source definition and material model. Save the native project and complete `templates/run_record.json`. Preserve aborted results only as diagnostics.

For a deep return-loss claim, check noise floor and convergence rather than relying on a single sample. Check accepted/radiated/dissipated power balance and distinguish directivity, gain, realized gain, radiation efficiency and total efficiency.

## 6. Export

Export S11 magnitude in dB versus GHz. The Python tool expects the exact columns `frequency_ghz,s11_db`. CST exports with proprietary headers can be normalized manually or in a spreadsheet. Keep the original export alongside the normalized CSV. Do not convert by merely relabeling units.

Export farfield plots and tabular metrics separately. Name runs by topology, parameter value, feed, mesh revision and completion status.

## 7. Native model publication

Keep the saved `.cst` and its matching companion directory together. Test reopening from a fresh repository clone before relying on the repository as an archive. Preserve the native model, required model files and any solver data needed for the intended rerun/result review. Temporary files and software license files should not be published. Check individual file sizes and use appropriate large-file storage when necessary.
