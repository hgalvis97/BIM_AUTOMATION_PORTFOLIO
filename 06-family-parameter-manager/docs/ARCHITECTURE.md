# Architecture and Maintenance

## Runtime layout

| Module | Responsibility |
|---|---|
| pushbutton/script.py | Locate project, load inputs, show preview, exact-plan confirmation, progress and results |
| lib/p06/inputs.py | Strict JSON/CSV loading, definition TXT identity checks, safe relative paths and SHA-256 |
| lib/p06/plan.py | Pure operation decisions, family-level blocking and read-only inventory orchestration |
| lib/p06/revit.py | Revit 2024 document adapter: ownership, inventory, definition addition, assignments and SaveAs |
| lib/p06/writer.py | Shared selection restoration, checked Transaction, stale-plan rejection and reopen verification |
| lib/p06/batch.py | Per-family execution, cooperative cancellation and incremental report tables |
| lib/p06/audit.py | Offline versioned export comparison through explicit source/output lineage |

The project root is located relative to the button layout. Keep src, config,
tests and the necessary data together. Pure modules do not import Autodesk;
revit.py imports Autodesk.Revit.DB and the UI entry point imports pyRevit.
Do not replace these boundaries with imports from another portfolio project's
implementation.

## Data flow

1. inputs.load validates JSON, canonical TXT and explicit per-type CSV.
2. plan.preview reads each requested file revision through the Revit adapter.
3. plan.decide returns ADD/SET/NO_CHANGE/SKIP/CONFLICT and family eligibility.
4. Dry run stops after printing the preview.
5. Execution requires the displayed plan's confirmation, unchanged inputs,
   compatible target metadata and unchanged source bytes/snapshot.
6. writer.modify performs ADD/SET inside a Transaction for that family.
7. SaveAs publishes to a new run/copies path without overwrite.
8. The output is reopened and its metadata/full type-value map is checked.
9. batch records terminal outcomes and final source hashes.

A family status and its individual operation rows are different concepts.
Door with only equal values can have NO_CHANGE; a family containing a preserved
different request can be SKIPPED. A conflict is represented at family scope with
pending assignments marked FAMILY_BLOCKED.

## Revit API boundaries

- Application.Documents and Document.PathName protect already-open user files.
  The adapter claims only newly opened documents whose paths match its request.
  Uncertain ownership causes a Stop rather than closing arbitrary documents.
- BasicFileInfo.Extract checks later-version/worksharing flags before
  Application.OpenDocumentFile. The host requires VersionNumber 2024.
  This is not certification for every older format or upgrade behavior.
- Document.IsFamilyDocument and IsReadOnly gate inventory/write availability.
  Tool-owned documents close with Close(False).
- FamilyManager.Parameters and Types provide actual definitions and type names.
  Definition.GetDataType, StorageType and GetGroupTypeId check semantic metadata;
  shared GUID identifies the canonical definition. Same-name/different-GUID,
  nonshared definitions, scope/type/group incompatibilities, formulas and
  non-writable/reporting parameters block the family.
- FamilyType.HasValue / AsString read actual text values. Unread values in a
  conflict snapshot are unknown, not proof of blank stored text.
- Application.SharedParametersFilename is temporarily selected inside finally
  protection. OpenSharedParameterFile resolves Portfolio_Standards and the exact
  ExternalDefinition. FamilyManager.AddParameter uses GroupTypeId.IdentityData
  and false for Type.
- FamilyManager.CurrentType selects the recipient of FamilyManager.Set.
  The adapter restores the previous current type when available.
- Transaction.Start/Commit/RollBack statuses are checked. Commit is an in-memory
  outcome, separate from Document.SaveAs.
- SaveAsOptions.OverwriteExistingFile=false protects existing destinations.
  Reopening verifies the canonical metadata and complete expected type map,
  including unlisted/preserved types.

## Safety and failure states

One Transaction per family isolates normal failures. An exception inside an
active Transaction triggers rollback. If ownership, rollback or closure becomes
uncertain, stop later processing and request manual inspection. Verified outputs
already saved are retained. No crash recovery or atomic batch-wide file rollback
is implemented.

The batch rechecks input hashes, config/CSV/definition identity and snapshots.
These checks are not filesystem locks; do not edit files concurrently.
Hash equality proves byte identity, not every aspect of model validity.
The adapter is a safety policy, not independently certified identity handling
for every possible document/path alias or Revit failure mode.

## Extending and troubleshooting

Keep parameter-definition/policy changes versioned and covered by pure tests.
Add Revit-dependent behavior behind the adapter. Preserve input/output CSV
contracts and old/new revision lineage; make breaking changes explicit.
Keep runtime syntax compatible with IronPython 2.7 and API calls compatible
with Revit 2024. Never infer compatibility from CPython tests alone.

Before a runtime change, identify which pure and local Revit checks exercise
it. Validate the relevant cases, then update VALIDATION.md and the matrix with
actual results. Do not add production failure switches to exercise exceptions;
the post-ADD rollback harness is dormant under tests/local-harness.
