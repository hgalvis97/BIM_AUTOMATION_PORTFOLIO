> Current implementation update (2026-12-13): M02 identity review and M03–M05 code are implemented; M06 acceptance preparation is available in [the milestone review guide](docs/MILESTONE_REVIEW.md). Earlier descriptions of unimplemented features below are historical baseline context. New live Revit acceptance remains NOT_RUN; M02 historical acceptance remains PARTIAL.

# Revit Family Library Auditor

**M02 lifecycle corrections and M03–M05 inventory/audit/export: IMPLEMENTED. M06 local acceptance: PREPARED, NOT_RUN.** Cloud validation: 58 standalone tests pass and 11 runtime sources pass CPython AST / Python 2-compatible grammar parsing. These are not installed IronPython or Revit execution results. Historical M02 Revit acceptance remains PARTIAL.

Start with [the milestone learning and acceptance guide](docs/MILESTONE_REVIEW.md). It explains API usage, architecture, review files, manual procedures, expected results and evidence per milestone. Select **Audit and export (M03-M05)** in the pyRevit command; provide a stable logical library ID. Reports are written to `outputs/<audit_run_id>/`. No family modifications, transactions, saves or upgrades are performed.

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
src/             M01 discovery/configuration and M02 lifecycle/Revit adapter
outputs/         Local reports (ignored)
```

Original and controlled RFA files remain unchanged. Exact Git exceptions now allow the eleven selected fixtures; backups, outputs and private context remain excluded. Commit approval is pending. Before pushing Autodesk content, confirm repository privacy and applicable content-use permissions.

## Next milestone

M00 was committed and published as `444fab3`. M01 is committed and published as `6154a66`. The user authorized publishing the current M02 development package for Cloud continuation; local M02 acceptance remains partial. [M01 local acceptance](tests/M01_MANUAL.md) is recorded for discovery, empty input, unsupported-schema rejection and user-reported cancellation. M02 has now been authorized and implemented. Follow [M02 local acceptance](tests/M02_MANUAL.md) before declaring the new lifecycle Revit-tested or beginning M03. Independent saved-file metadata verification and Timber GUID evidence remain pending.

M01 validates the selected UTF-8 JSON before folder selection/discovery, excludes four-digit numbered backups case-insensitively, sorts names deterministically, skips subdirectories/symlinks and rejects case-only filename collisions. It lists RFA candidates without opening them, so the deliberately invalid fixture is still a candidate. Names and paths are escaped in the output. Both dialogs can be cancelled quietly.

See the [configuration contract](docs/CONFIGURATION.md), [future export contract](docs/EXPORT_CONTRACT.md), [technical plan](PLAN.md) and [full later integration procedure](tests/REVIT_INTEGRATION.md). No Revit document API is imported by M01.

## M02 first local test

Reload pyRevit, then select **Inspect families (M02)** in the new workflow selector. Choose the canonical JSON and controlled-family folder. Close fixture family documents yourself before the first run; leave a practice project open. Expected current-version files report COMPLETED, actual family/category metadata, CLOSED_WITHOUT_SAVE and UNCHANGED. Already-open files are skipped. A failed version gate never falls back to opening.

Use **Discover files (M01)** to retain filename-only behavior. M02 performs no parameter compliance audit or CSV export. See [API decisions](docs/M02_API_NOTES.md) for exact preflight/ownership rules and [M02_MANUAL.md](tests/M02_MANUAL.md) for the invalid-file, already-open and failure cases. No valid RFA was modified during implementation.

Local M02 note: an empty OwnerFamily.Name is preserved as unavailable. The display can use Document.Title, labelled with its source and name status REVIEW; it is never stored as a fabricated internal name. See [first local result](screenshots/14-m02-first-inspection-empty-family-name.png).

## Development tracking policy update

Instructions, context and both Project 05 plans are eligible for tracking under the user's current development policy; privacy/release cleanup is deferred. The eleven fixtures remain allowed, while backups, caches, journals and generated outputs remain excluded. See [tracking policy](docs/GIT_FIXTURE_TRACKING_PROPOSAL.md). PLAN.md is authoritative; the numbered plan is historical context. The user authorized publishing this development tracking policy with the current package.
