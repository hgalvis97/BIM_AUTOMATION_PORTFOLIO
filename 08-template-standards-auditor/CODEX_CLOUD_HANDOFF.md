# Cloud implementation handoff

Use feature/08-template-standards-auditor. Original Cloud preparation commit:
19401189deadafd32e71524214fae74261042adb.
Real fixture update was published as b13aa7c. Remaining development now runs locally.
Verify the latest checkout includes config/revit_template_standard.json and target.rvt.
Base: main eff18a9e51e9cf2c93b51d16c688ef74e699e1bc.
Read PLAN.md and docs/data-contract.md. Modify only Project 08.
Private instructions are excluded; required technical rules are in these documents.
No dependencies/architecture changes or commit/push without explicit authorization.

## Implementation scope

Parallel synthetic development is approved. Implement only the milestones requested by
the Cloud task. Recommended first scope: M01/M02, validation/comparison/CSV.
Later Revit adapters require explicit task scope.
Keep IronPython-compatible pure modules independent of Autodesk/pyRevit.
Schemas are development aids; runtime semantic validation uses the standard library.

Synthetic inputs: config/template_standard.json, both schemas, tests/fixtures and
tests/expected_results.csv. The exact synthetic oracle remains 37 rows.

Manual inputs: config/revit_template_standard.json, config/shared_parameters.txt,
sample-models/reference.rvt, target.rvt, tests/revit_expected_results.csv.
See docs/test-environment.md for the six reported deviations and evidence limits.
The manual 35-row oracle is scoped: default Revit extras can produce further findings.
The actual shared GUID differs from the invented synthetic GUID; never replace one with
the other or infer that synthetic snapshots represent the binary models.

## Validation boundary

Models were saved/closed and hashed; no independent API inventory exists.
Manual configuration provenance is MANUAL_REPORTED, not REVIT_VERIFIED.
Do not overwrite binaries, install Revit, fabricate screenshots or claim Revit success.
Implement supported handling of the additional provenance token as documented.
Report exact tests, runtime, SHA, changed files and integration blockers.
Adapters, if authorized, require Revit 2024 documentation checks plus local execution under
REVIT_INTEGRATION.md. Pure tests do not establish model conformity.

## Project 09 reuse

Carry standard versions, document keys, fixture hashes and audit run IDs with reports.
Preserve inputs. Project 09 uses independent write copies, previews/conflict decisions,
transactions/rollback, repeat runs for idempotency and re-auditing.
NOT_EVALUATED/ERROR findings block guessed repair. Do not implement Project 09 here.

## Local continuation

M01 contract loading/validation is implemented in p08_contracts.py.
29 pure tests passed on the bundled CPython 3.12.3 runtime; IronPython/Revit remain NOT_RUN.
See docs/m01-validation.md. M02 has not been started.

## Original bundle now recovered

The subsequent Project08.bundle contains M01-M06 through b375462.
Its code is active; previous notes about M02 being unstarted are historical local-checkout
notes from before the bundle was located. See docs/cloud-bundle-import.md.
No further Cloud implementation task is needed for the current local acceptance work.
