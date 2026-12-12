# Revit Family Library Auditor

**M00 — Test Data Preparation:** finalized for staged review, including all eleven fixtures and the technical Cloud handoff. **Independent Revit/API verification: pending.** The auditor is not implemented and no integration tests have run.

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
src/             Reserved extension structure; no auditor code yet
outputs/         Local reports (ignored)
```

Original and controlled RFA files remain unchanged. Exact Git exceptions now allow the eleven selected fixtures; backups, outputs and private context remain excluded. Commit approval is pending. Before pushing Autodesk content, confirm repository privacy and applicable content-use permissions.

## Next milestone

Review the staged M00 resources and approve Commit 02 when ready. No commit or push has been performed. See [technical plan](PLAN.md), [Cloud handoff](docs/CODEX_CLOUD_HANDOFF.md), [repository readiness](docs/REPOSITORY_READINESS.md) and [local integration instructions](tests/REVIT_INTEGRATION.md). Cloud implementation begins with M01 only after authorization and availability of the approved branch. Independent saved-file verification and Timber GUID evidence remain pending; all real integration results are NOT_RUN.
