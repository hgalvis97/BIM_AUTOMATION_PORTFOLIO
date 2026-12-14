# Project 06 - Batch Family Parameter Manager

Updated 2026-12-13. Status: TEST_PREPARATION_ONLY.
Target: Autodesk Revit 2024.3, English UI, pyRevit 7.1, IronPython, Windows.
Branch: feature/06-family-parameter-manager; main baseline eff18a9.

## Approved objective and MVP

Manage canonical Portfolio_ContentCode shared Text Type parameter
(f19af914-3a22-451e-b58d-4f82c4903b87).
JSON holds definition/policies; CSV holds relative_path,type_name,new_value.

Support ADD, SET, NO_CHANGE, SKIP and CONFLICT. Add missing definitions and fill
empty values; preserve differing existing values unless overwrite_existing=true.
Incompatible GUID, scope, data type, formula or non-writable target blocks the
entire affected family, not unrelated families. Never automatically replace,
delete, rename or convert parameters. Preserve sources; save independent copies
and verify by reopening. Dry run, confirmation, rollback and idempotency required.
No geometry, formula or instance-parameter modifications are in scope.

docs/INPUT_CONTRACT.md records prepared serialization and planning conventions.
No runtime, parser, planner, adapter, UI or tests are implemented by preparation.

## Prepared resources

Five original RFA, five controlled RFA, one invalid text RFA, two Shared Parameter
definitions and a 13-resource SHA-256 manifest. Safe JSON defaults; real CSV header
only; clearly synthetic example; observed type labels with evidence limits.
Expected-results matrix, failure adapter specification and local instructions.
11 exact RFA paths are eligible for Git tracking; .gitattributes preserves bytes.
Backups, temporary files, working copies, outputs and private context stay ignored.

## Milestones

| Milestone | Implementation scope | Required verification |
|---|---|---|
| M01 - Change contract and dry run | Input loader, inventory, pure planner, preview/cancellation | Correct decisions; no Transaction/save; family blocking |
| M02 - Single-family addition | Definition resolution, Transaction/rollback, global-path restoration | Actual metadata, rollback and ownership safety locally |
| M03 - Type values and safe save | CurrentType/Set, independent SaveAs, reopen verification | Exact requested/preserved values; sources unchanged |
| M04 - Batch and recovery | Per-family lifecycle, cancellation, terminal logs, repeat run | Partial failures isolated; idempotency on outputs |
| M05 - Re-audit integration | Consume versioned export contract | Pending locally verified P05 exports |
| M06 - Acceptance and checkpoint | Reconciled evidence, limits, demo/documentation | Relevant local acceptance and preservation evidence |

One milestone at a time; implementation needs a separate user request.
tests/expected_results.csv and tests/LOCAL_VALIDATION.md describe prepared cases.
Controlled adapters need no extra physical failure RFA and never establish live
Revit integration success. No extensive tests during preparation.

## Future architecture

Use existing FamilyParameterTools.extension layout and uniquely prefixed modules.
Separate pure validation/planning from project-owned Revit adapters.
No P05 source imports and no new dependencies without approval.
Resolve ExternalDefinition by GUID; restore SharedParametersFilename in finally.
Select actual FamilyManager.CurrentType before per-type assignment.
One Transaction per family; inspect commit/rollback statuses, never save sources.
SaveAs only after commit; reopen outputs before verified success.
Stop unsafe processing on uncertain ownership, rollback or failed close.
Verify API signatures against Revit 2024 during implementation; assume neither
newer APIs nor CPython package compatibility.

## Reporting and integration

Future change_plan.csv and changes.csv must distinguish operations from lifecycle
states and record source hashes, exact family/type identity, old-value status,
requested value, reason, transaction/save/verification outcomes and output path.
Source changes invalidate preview. Use a new output folder per run; no overwrite.

M05 references docs/P05_EXPORT_CONTRACT_v1.md, a documentation snapshot only.
Preserve revision/run identities and explicit original-to-output lineage.
No unfinished P05 implementation is a runtime dependency. Real re-audit is pending.

## Next step

Complete actual input values and only missing saved type facts, reusing existing
inspection evidence. Authorize M01 independently with docs/CODEX_CLOUD_HANDOFF.md.
No commit, push, merge or automatic next-milestone work.
