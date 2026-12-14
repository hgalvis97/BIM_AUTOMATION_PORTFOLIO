# Codex Cloud Handoff - Project 06

Prepared 2026-12-13. Current authorization ends at test preparation.
Do not implement until a separate explicit user request. No automatic commit,
push, merge or next milestone.

## Checkout and limits

Branch feature/06-family-parameter-manager, main baseline
eff18a9e51e9cf2c93b51d16c688ef74e699e1bc.
The user authorized committing and pushing this preparation snapshot. Cloud
must select feature/06-family-parameter-manager after the push succeeds.
Confirm the remote revision before starting; implementation remains separately authorized.
Work only inside 06-family-parameter-manager/. Preserve other changes/worktrees.
Do not import, modify or depend on P05 source, independently developed in Cloud.
Root AGENTS.md is private/local, not part of the tracked handoff. This document
and PLAN.md carry the technical requirements needed for implementation.

## Read first

PLAN.md; docs/INPUT_CONTRACT.md; config/change_rules.json;
tests/fixture_manifest.csv; tests/type_name_evidence.csv;
tests/expected_results.csv; tests/ADAPTER_SCENARIOS.md;
tests/LOCAL_VALIDATION.md; docs/test-environment.md.

## Approved behavior

Canonical Portfolio_ContentCode shared Text Type; operations ADD, SET, NO_CHANGE,
SKIP, CONFLICT. Fill missing/empty; preserve differing text unless
overwrite_existing=true. Conflicting GUID/scope/data type, formula or non-writable
target blocks all changes to that family. Never replace/delete/rename/convert.
Dry run, exact preview confirmation, rollback, source preservation, independent
outputs, no overwrite, reopening verification and idempotency are required.
No Transaction or save in dry run.

Revit 2024.3, English UI, pyRevit 7.1, IronPython, Windows.
No new dependency or architectural change without approval. CPython pure tests
do not certify IronPython or Autodesk behavior. Verify Revit 2024 API signatures
during implementation. Do not install Revit or simulate integration success in Cloud.

## Suggested next task: M01 only, after authorization

Implement strict JSON/CSV validation, project-owned inventory adapter, pure
planner and pyRevit preview/cancellation. No write path in M01.
Use existing extension placeholders and uniquely prefixed project modules.
Keep pure modules free of Autodesk imports. Implement meaningful tests from the
prepared matrix with controlled adapters. No later milestone without approval.

The input contract includes preparation conventions (exact matching, CSV encoding,
complete ADD coverage, operation/lifecycle separation). Escalate inconsistencies
before changing these rather than silently broadening the MVP.

config/type_values.csv is header-only and must fail empty-input validation.
Synthetic names in examples/type_values.synthetic.csv are not actual RFA/types.
Only three UI labels have documented evidence, with saved-inventory limits.
Do not invent real types/values or ask the user to repeat completed P05 inspection.
Real values are required for local acceptance, not synthetic planner implementation.

## Fixtures and failures

Manifest: 11 selected RFA plus two Shared Parameter definitions, with SHA-256.
Verify bytes after transfer; .gitattributes preserves all selected RFA, including
the intentionally invalid text fixture. Never save/upgrade source fixtures.
Future local writes use independent disposable inputs, not preserved sources.
Controlled adapters cover rollback/commit/SaveAs/reopen/partial failures without
additional physical failure fixtures. They verify policy, not actual Revit API.
Use milestone-specific local instructions for live evidence.

## M05 boundary

docs/P05_EXPORT_CONTRACT_v1.md snapshots documented v1.0.0 and its provenance
hash is in docs/EXPORT_CONTRACT_PROVENANCE.md.
No verified producer export dataset is supplied. Real M05 remains pending until
P05 exports are locally verified. Synthetic contract datasets must be labelled.
No runtime import or automatic execution of unfinished P05 code is allowed.

## Return evidence

List changed files, exact checks/outcomes, limitations, real inputs still missing
and local Revit steps. Distinguish IMPLEMENTED, STATIC_CHECKED, PURE_TESTED,
REVIT_TESTED. All current P06 application scenarios are NOT_RUN.
English code/comments/UI/technical docs; Spanish user explanations.
Do not include private or career context in tracked resources.
