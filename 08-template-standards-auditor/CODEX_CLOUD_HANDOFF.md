# Cloud implementation handoff

## Checkout and scope

Use feature/08-template-standards-auditor after preparation commit approval/publication.
Base: main eff18a9e51e9cf2c93b51d16c688ef74e699e1bc.
Preparation commit SHA: not yet assigned; verify git log after publication.
Confirm this file and manifest resources exist; never start from another project's branch.
Read PLAN.md and docs/data-contract.md. Modify only 08-template-standards-auditor/.
Private instructions are not published; required technical rules are included here.

Parallel synthetic development is approved while local preparation continues.
Implement only milestones authorized by the Cloud task. Recommended first scope: M01/M02,
contract loading, comparison and CSV reporting. Later adapters need explicit task scope.
Do not commit/push unless explicitly authorized in the Cloud task.

Use config/template_standard.json, both schemas, tests/fixtures/synthetic_*_inventory.json,
tests/expected_results.csv and tests/synthetic-cases.md.
Keep pure modules independent of Revit and compatible with IronPython syntax/stdlib.
Schemas are development aids; implement runtime semantic validation.
No dependencies without approval.
Test malformed inputs, missing/extra/mismatched components, unsupported/partial extraction,
GUID identity, deterministic output and CSV round-trips.

## Evidence limits

The synthetic GUID/settings/filter definitions are invented, not facts about reference.rvt.
The binary is incomplete and must not be rewritten. target.rvt is unavailable.
Do not install Revit, fabricate evidence, replace binaries or claim API execution success.
Synthetic tests cannot establish REVIT_TESTED.
If adapters are later authorized, check Revit 2024 documentation and retain local acceptance
gates in REVIT_INTEGRATION.md.
Report changed files, exact commands/results, SHA, blockers and any contract migration.
Separate static/pure/Revit evidence.

## Project 09

Carry standard version, document_key, fixture hashes and audit_run_id with snapshots/findings.
Project 09 uses independent write copies, previews changes, resolves name/GUID conflicts,
uses transactions/rollback, repeats for idempotency and re-audits.
NOT_EVALUATED/ERROR block automatic correction. Never guess repairs.
Do not implement Project 09 here.
