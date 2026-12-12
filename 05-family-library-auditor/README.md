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

Target: Windows, Revit 2024.3 with Spanish UI, pyRevit 7.1 and IronPython. See [environment evidence](docs/ENVIRONMENT.md) for what was actually observed and what remains unverified.

Five existing local families were selected: a door, a window, a base cabinet, a PVC elbow and timber. These are filename-based descriptions; Revit categories, author, release and type counts still require inspection. See [family selection](examples/family_selection.json). No family binaries are distributed in this repository.

## BIM standard

`Portfolio_ContentCode` must be a shared **Text / Type** parameter with GUID `f19af914-3a22-451e-b58d-4f82c4903b87` and a nonblank value for every audited type. The existing definition is preserved in [shared_parameters.txt](config/shared_parameters.txt). [family_standards.json](config/family_standards.json) records the initial standard; its category rules remain empty until actual categories are verified. It is not an executable audit configuration yet.

Read [BIM standards](docs/BIM_STANDARDS.md) and the [manual checklist](tests/manual_test_plan.md) before preparing variants. Do not edit original RFA files.

## Next milestone

Confirm the installed Revit release and pyRevit engine in Revit, inspect all selected family categories and types, and create separate controlled fixtures. Then implement family discovery and freeze the executable rules contract. See [verification log](docs/VALIDATION_LOG.md) for current limitations.
