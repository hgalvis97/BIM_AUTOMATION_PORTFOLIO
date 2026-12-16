# Operations and Troubleshooting

## Standard workflow

1. Prepare independent closed working copies. Preserve the manifest fixtures.
2. Set JSON input root/CSV/definition paths relative to this project.
3. Supply exact type names and nonblank codes. Use complete coverage for ADD.
4. Keep dry_run=true and overwrite_existing=false; inspect the preview.
5. If the plan matches the intended change, set dry_run=false and run again.
   Review the new plan and choose Execute this plan or Cancel.
6. Inspect changes.csv and both source/output revisions. Use only
   COMMITTED_SAVED_VERIFIED copies for downstream tasks.
7. Restore safe JSON settings after the operation.

The shipped defaults use sample-models/02-working-families and the approved
six-row Window CSV. Fresh checkouts need that ignored working directory recreated.
For independent scenarios, an outputs/<scenario>/input root is allowed for
execution. Keep execution.output_root exactly outputs.

## Explicit overwrite

Use a new independent input derived from a verified compatible family.
Select only the types to update in a separate CSV. Set overwrite_existing=true.
The preview must show SET / OVERWRITE with the exact old/new values.
Unlisted types are preserved and included in the output verification.
Disabling overwrite preserves different nonblank text with SKIP / PRESERVE_EXISTING.
Existing output files are never overwritten by this policy.
Restore overwrite_existing=false afterward.

## Idempotency

Set input root to verified outputs/<old-run-id>/copies and request the values
already present. The preview should contain only NO_CHANGE for satisfied targets.
Confirmed execution may write new report tables but must not save another RFA.
An unchanged original input would request the original changes again and is
not the semantic repeat test. A different preserved request remains SKIP.

## Cancellation and recovery

Cancel at the exact-plan dialog records CANCELLED / DECLINED without Transactions
or output RFA. The progress bar supports cooperative cancellation between
families; it does not interrupt a running Transaction/SaveAs. Earlier verified
outputs remain. The progress-bar UI has not been manually accepted locally;
its callback policy has controlled-adapter coverage.

Normal per-family conflict/error handling continues to later files. Unsafe
ownership, uncertain rollback, failed closure or changed inputs can stop the batch.
Do not restart blindly. Inspect active documents, current Transaction state,
Shared Parameters selection and the report. Preserve sources and reports before
diagnosing an error. Never force-save or force-close unrelated user documents.

A failed SaveAs/reopen can leave an unverified file. Keep it isolated and exclude
it from re-audit, repeat runs or delivery. The tool does not guarantee recovery
after process crash, storage failure or externally concurrent edits.

## Report contracts

change_plan.csv header:

~~~text
run_id,relative_path,source_hash,parameter_key,overwrite_existing,type_name,operation,old_status,old_value,new_value,reason
~~~

changes.csv header:

~~~text
run_id,relative_path,source_hash,preflight,status,reason,transaction,save,verification,output_relative_path,output_hash,final_source_hash,elapsed_ms
~~~

Join on run_id and relative_path. Source paths are relative to the selected
input root; output_relative_path is relative to the run's copies directory.
Empty type_name means a family-level operation. old_status distinguishes
missing/unset/empty/present/unknown/N/A; blank CSV cells alone are ambiguous.
Only a matching source hash and COMMITTED_SAVED_VERIFIED result support a
verified lineage link. elapsed_ms is processing time, not measured labor savings.

Dry run prints JSON and creates no report tables. Declined confirmed-mode
execution creates cancellation reports. Fatal input/preview failures may end
before reports exist. Counts must reconcile with selected requests.
Conflict reasons are in change_plan.csv actions; changes.csv's reason can be
empty for a normal CONFLICT record.

## Re-audit through Project 05 exports

Use the external read-only auditor to scan actual verified copies with the same
standard ID/version as the baseline. Keep families closed. Validate complete
seven-file exports using the producer contract, then pass versioned tables to
p06.audit. No Project 05 source modules are imported.

From the project with src/FamilyParameterTools.extension/lib on PYTHONPATH:

~~~python
import json
from p06 import audit
from p06.batch import CHANGES

def dataset(folder):
    with open(folder + '/manifest.json') as handle:
        manifest = json.load(handle)
    return audit.index(
        manifest,
        audit.read(folder + '/families.csv', audit.FAMILIES),
        audit.read(folder + '/findings.csv', audit.FINDINGS))

# Substitute actual compatible dataset/report paths and approved rule IDs.
before = dataset(before_folder)
after = dataset(after_folder)
changes = audit.read(changes_path, ','.join(CHANGES.split()))
result = audit.compare(before, after, changes, selected_rule_ids)
~~~

This comparison is offline. It validates identity/headers and comparable revisions;
it does not independently validate every producer table or evaluate Revit models.
Before/after library IDs can differ; file IDs must remain valid within each dataset.
P06 source/output hashes provide the cross-run lineage.

Only comparable FAIL -> PASS with the same expected result is FIXED.
NOT_APPLICABLE -> PASS and newly observed targets are not additional fixes.
Blocked families retain OPEN_CONFLICT; unavailable comparisons remain unassessed.
Evidence subsets under docs/evidence/m05 contain comparator tables, not complete
seven-file export directories. Their README states exactly what was retained.

## Troubleshooting

| Symptom | Check/action |
|---|---|
| Button absent | Correct absolute src extension path, one checkout loaded, pyRevit attachment, reload |
| No requested values in CSV | Header-only input; supply explicit approved rows |
| Invalid CSV/unsafe path | Exact header, quote escaping, duplicates, blank values and relative paths |
| INCOMPLETE_COVERAGE | Missing definition requires values for every actual type |
| UNKNOWN_TYPE | Exact saved name/case; do not infer from dimensions |
| GUID/BINDING/TEXT conflict | Inspect actual metadata; MVP never replaces or converts definitions |
| ALREADY_OPEN | Close the user-owned working family yourself if appropriate; never force-close unrelated work |
| PREFLIGHT_* / ERROR | Inspect phase/version/read access; invalid RFA can be rejected before opening |
| SAVE_FAILED | Existing destination, access/storage error; do not treat commit as saved success |
| VERIFY_FAILED | Isolate output; compare reopened metadata/values and hashes |
| SAFETY_STOP | Inspect documents/Transaction/shared selection before retrying |
| Generic safety warning with successful totals | Final alert always includes recovery text; use actual changes.csv statuses to decide whether a stop occurred |

Report issues with runtime revision, observed environment, exact input/config
revision, sanitized report rows and expected/actual results. Avoid private
absolute paths or unrelated model data.
