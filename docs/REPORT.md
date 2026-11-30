# Microwave and Antenna Engineering

**Technical report — CAD modeling and simulation setup**

Numerical performance evaluation is the next project phase.

## 1. Problem Statement

The project develops a consistent CAD and simulation workflow for three sub-GHz patch topologies. It organizes native model storage, parameterized geometry and exported S11 processing so the numerical study can be continued reproducibly.

The triple-slot project considers central lengths of 75, 76.5 and 83.65 mm. The present phase is CAD modeling and simulation setup; performance evaluation is scheduled next.

## 2. Engineering Background

The rectangular patch uses transmission-line starting dimensions with effective permittivity and fringing correction. Slot loading changes the available current paths and therefore requires full-wave evaluation rather than direct use of the unslotted resonance formula.

Project 03 follows the dimensional study in the referenced paper. Its complete coordinate and excitation definitions are given in the technical notes. The other two designs provide independent topology comparisons.

## 3. Methodology

1. Store geometry/material inputs as named parameters and generate history-based macros and SVG drawings.
2. Retain native CST projects together with all existing companion files.
3. Validate geometry bounds, materials, frequency range and each overridden slot length before generating a macro.
4. Inspect the feed contacts and mesh in a working CST copy.
5. Complete numerical sweeps and convergence checks in the next phase.
6. Export S11 and farfield data with the associated run record.
7. Process results using tested CSV analysis tools and compare configurations with consistent reference planes.

Editing a JSON file does not update an existing native project automatically. Record the native or regenerated revision used for every run.

## 4. Evaluation Plan

| Deliverable | Current record |
|---|---|
| Three CAD topologies | Native files, macros and drawings retained |
| Paper central-slot presets | 75 / 76.5 / 83.65 mm |
| Automated software checks | Regression tests and repository checks |
| Numerical performance study | Next project phase |
| Fabrication/measurement | Outside the present phase |

Existing companion solver files are archived without being relabeled as final results. Report resonance, matching, bandwidth or radiation values only after associating a completed, checked run with its input configuration. Use the run-record and results-summary templates.

The paper's values remain in the technical notes as comparison targets, not repository-generated results.

## 5. Discussion

Direct edge feeding does not by itself guarantee a 50 Ω patch input. Slot loading, board extent and source/reference definitions can change the response. The numerical study should assess these factors before attributing frequency shifts solely to slot length.

For an 8 GB computer, a resource-bounded preliminary mesh is useful, but convergence cannot be inferred from a low cell count. Preserve local slot/feed resolution, check power balance and compare independent refinements.

The source paper's waveguide feed differs from the current construction macro's discrete source. Reference-plane control and source-contact inspection are necessary for a defensible comparison.

## 6. Conclusion

The release consolidates three native antenna projects with parameterized geometry, consistent drawings and a reproducible analysis workflow. The repository is ready for the next phase of numerical simulation and result recording.

Native files are preserved independently of software/documentation improvements. The next milestones are completed S11/farfield runs and documented convergence.

## 7. Contribution

The project contribution is an organized antenna-modeling workflow: native project preservation, explicit parameter definitions, reusable construction code, source traceability and regression-tested S11 analysis.

The current release is a CAD/setup deliverable. Claims of improved performance, a new topology or measured validation require evidence from subsequent work.
