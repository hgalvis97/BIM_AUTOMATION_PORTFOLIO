# Revit Family Library Auditor

**M01 — Discovery and configuration validation: IMPLEMENTED / STATIC_CHECKED / PURE_TESTED.** Seventeen CPython tests pass; five runtime sources compile with IronPython 2.7.12. **REVIT_TESTED: M01 LOCAL ACCEPTANCE RECORDED** — four screenshot-observed cases and two user-reported cancellation cases. Full evidence and limitations are in [M01 acceptance](tests/M01_MANUAL.md). Document opening, metadata auditing and exports are not implemented yet.

Project branch: `feature/05-family-library-auditor`. This project prepares a read-only audit of loadable Revit families for a multidisciplinary residential content library.

## Preparation deliverables

- [Test environment and workflow](docs/test-environment.md): acquisition, family behavior, language issue, evidence and remaining checks.
- [Residential BIM Content Standard v1.0](config/family_standards.json) and [configuration contract](docs/CONFIGURATION.md).
- [Canonical shared definition](config/shared_parameters.txt) and [conflict definition](config/shared_parameters_conflict.txt), differing only by GUID.
- [Expected results](tests/expected_results.csv): door PASS; window, cabinet, elbow and Timber FAIL for deliberate conditions; invalid file ERROR. Actual results remain NOT_RUN.
- [Fixture manifest](tests/fixture_manifest.csv): actual sizes and SHA-256 for five originals, five controlled copies and one intentionally invalid text fixture.
- [Full local fixture inventory](tests/fixture_inventory.csv): selected files and six preserved Revit backups.
- [Manual verification checklist](tests/manual_test_plan.md), [validation log](docs/VALIDATION_LOG.md) and [applied Git tracking policy](docs/GIT_FIXTURE_TRACKING_PROPOSAL.md).

## Environment and standard

Target: Windows, Revit 2024.3 in English, pyRevit 7.1, IronPython and VS Code. See [observed environment evidence](docs/ENVIRONMENT.md); exact installed update and active engine remain unverified.

The custom standard requires shared Text parameter `Portfolio_ContentCode`, GUID `f19af914-3a22-451e-b58d-4f82c4903b87`, Type scope, Identity Data group and nonblank text on every type. It applies to every selected input family without category restrictions. The conflict definition uses GUID `2a34579b-a651-42e1-ba25-6deb7bf530f6` with the same name and properties.

## Workspace

```text
config/          Shared definitions and configurable requirements
docs/            Technical workflow, contracts, evidence and Git proposal
tests/           Expected matrix, manifest, inventory and manual checks
examples/        Historical original baseline and matrix pointer
screenshots/     Four user-supplied Revit preparation screenshots
sample-models/   Five originals, five controlled copies, invalid text (eleven selected files tracked; backups ignored)
src/             M01 pyRevit entrypoint and pure configuration/discovery helpers
outputs/         Local reports (ignored)
```

Original and controlled RFA files remain unchanged. Exact Git exceptions now allow the eleven selected fixtures; backups, outputs and private context remain excluded. Commit approval is pending. Before pushing Autodesk content, confirm repository privacy and applicable content-use permissions.

## Next milestone

M00 was committed and published as `444fab3`. M01 is implemented locally; this package is prepared for its authorized milestone commit. No M01 push is authorized. [M01 local acceptance](tests/M01_MANUAL.md) is recorded for discovery, empty input, unsupported-schema rejection and user-reported cancellation. Review the local changes for a milestone commit before authorizing M02 document lifecycle work. Independent saved-file metadata verification and Timber GUID evidence remain pending.

M01 validates the selected UTF-8 JSON before folder selection/discovery, excludes four-digit numbered backups case-insensitively, sorts names deterministically, skips subdirectories/symlinks and rejects case-only filename collisions. It lists RFA candidates without opening them, so the deliberately invalid fixture is still a candidate. Names and paths are escaped in the output. Both dialogs can be cancelled quietly.

See the [configuration contract](docs/CONFIGURATION.md), [future export contract](docs/EXPORT_CONTRACT.md), [technical plan](PLAN.md) and [full later integration procedure](tests/REVIT_INTEGRATION.md). No Revit document API is imported by M01.
