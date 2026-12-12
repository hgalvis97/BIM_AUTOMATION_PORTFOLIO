# Revit Family Library Auditor

Commit 01 — Environment & BIM Standards

Status: **IMPLEMENTED / STATIC_CHECKED** for environment documentation and BIM standard definition. **REVIT_TESTED: NOT RUN.** The auditor, discovery UI and export pipeline are not implemented yet.

This project will inspect local loadable Revit families without saving changes and report inventory and standards findings. This first commit establishes the workspace, selected family baseline and shared parameter identity.

## Workspace

```text
config/          Shared parameter definition and machine-readable standard
docs/            Environment, BIM standards and verification evidence
examples/        Sanitized family selection and original SHA-256 baseline
src/             Reserved pyRevit extension structure (no installed button yet)
tests/           Manual acceptance checklist
screenshots/     Reserved for actual Revit evidence
sample-models/   Local original and controlled RFA files; ignored by Git
outputs/         Local generated reports; ignored by Git
```

Branch: `feature/05-family-library-auditor`. Work is restricted to this project folder. Existing plans remain local context and are excluded from this commit.

## Environment and selected content

Target: Windows, Revit 2024.3 with English UI, pyRevit 7.1 and IronPython. English replaced Spanish during family acquisition. See [environment evidence](docs/ENVIRONMENT.md) for what was actually observed and what remains unverified.

Five local families were acquired individually through Load Autodesk Family: a door, a fixed window, a base cabinet, a PVC elbow and timber. Categories and characteristics reported during preparation are documented in [test environment and preparation](docs/test-environment.md); independent inspection of the saved RFA inventories remains pending. See [family selection and original hashes](examples/family_selection.json). No family binaries are distributed in this repository.

## BIM standard

`Portfolio_ContentCode` must be a shared **Text / Type** parameter under **Identity Data**, with GUID `f19af914-3a22-451e-b58d-4f82c4903b87` and a nonblank value for every audited type. The existing definition is preserved in [shared_parameters.txt](config/shared_parameters.txt). [family_standards.json](config/family_standards.json) records the initial standard; its category rules remain empty until actual categories are verified. It is not an executable audit configuration yet.

Read [BIM standards](docs/BIM_STANDARDS.md) and the [manual checklist](tests/manual_test_plan.md) before preparing variants. Do not edit original RFA files.

## Next milestone

Resume **M00.3 — Controlled Test Fixtures** with the door PASS case already being edited by the user. Follow the [family-specific expected results](examples/expected_results.csv) and [resumption checklist](docs/test-environment.md#resumption-checklist). Commit 02 will record completed fixture preparation and expected findings. Then finish configurable rules and begin M01 discovery. See [verification log](docs/VALIDATION_LOG.md) for current limitations.
