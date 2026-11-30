# Changelog

## Unreleased — 2026-11-29

### Added

- Project 04 directories and initial M00 documentation.
- Unmodified copy of the supplied master guide and historical shared context snapshot.
- Local, Git-ignored test-model copy from Project 01's sample.
- Environment observations, validation register and phase test plan.

### M01 implementation (manual validation pending)

- Independent `SmartQATools.extension`, `Smart QA` button and supplied coffee-cup icon.
- Host category inventory with stable IDs, counts, explicit scope/exclusions and supported category selection.
- Document guards, cancellable discovery, incomplete-result handling and escaped model text.
- IronPython 2.7.12 source compilation and behavioral fixtures using DB/UI doubles; all checks passed.
- Reproducible installation and manual validation instructions.

M00 approved and branch creation authorized by the user on 2026-11-29. No M01 Revit validation, approved release, commit, push or merge yet.

### M01 evidence and M02 implementation

- User demonstrated M01 category discovery/selection in Revit 2024.3: 16 Doors, 17 Windows, 33 selected instances, zero discovery errors. Independent count comparison and edge cases remain pending.
- Clarified general category inventory versus Doors/Windows-only initial audit coverage; additional rule packs remain post-MVP.
- Added instance/type extraction, finite length/spec validation, 64-bit IDs, per-run type cache and explicit read states.
- Added seven category-aware rules, indexed per-category duplicates, incomplete-index safeguards, evaluation/severity separation and coverage accounting.
- Connected confirmation, extraction, rules and interim result tables to the button; navigation and CSV remain M03.
- M01 regression fixtures and 34 M02 checks passed on installed IronPython 2.7.12; actual M02 Revit validation remains pending.
- User authorized local Project 04 implementation/documentation commit. No push or merge authorized.

### M03 report and export

- Added native Revit selection and show links to the findings table.
- Added optional CSV export with complete findings, a stable schema and explicit overwrite confirmation.
- Verified file serialization locally with IronPython. Live navigation and Excel import are pending.

### M04 audit resilience

- Apply the same inventory scope to discovery and detailed extraction.
- Show processing time and extraction status by category.
- Preserve finding order across collector runs and honor cancellation at the end of evaluation.
- Record local verification and the Revit checks for the updated audit flow.

### M05 configurable rules

- Added named profiles, per-run rule selection, validated JSON profiles and an example file.
- Added an optional required instance Comments rule for configurable categories.
- Report the active profile, version and rule applicability.

### M06 portfolio handoff

- Documented installation, the current rule and export behavior, and the verified Revit workflow.
- Added scoped agent instructions, a code map and data contracts for maintainers.
- Cross-linked the committed evidence and recorded pending live checks and publication status.
