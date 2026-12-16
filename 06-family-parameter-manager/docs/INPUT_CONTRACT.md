# Input Contract v1.0.0

Implemented in lib/p06. Exercised local results and limitations are recorded in VALIDATION.md and ACCEPTANCE_SUMMARY.md.
Approved architecture: JSON definitions/policies and CSV explicit values per type.

## JSON

config/change_rules.json uses canonical Portfolio_ContentCode, shared Text,
Type and Identity Data. overwrite_existing=false preserves differing values.
Set it explicitly to true for a separate overwrite run, then review its preview.
dry_run=true is the safe default. Disabling dry run never bypasses confirmation.
Paths in JSON are project-relative. The TXT definition group is distinct from the
family UI group; the adapter must map group metadata to stable Revit 2024
identifiers without searching localized parameter display names.

Unknown schema versions/fields, invalid types, missing required fields,
contradictory safety switches or mismatched definition GUID/name/Text block preflight.
Replacement, deletion, renaming, scope conversion, source writes and output
overwrite are unsupported even if someone edits their safety switches to true.
The loader uses standard library modules.

## CSV

Exact header: relative_path,type_name,new_value

UTF-8; optional input BOM accepted; comma separator; CRLF or LF input;
standard double-quote escaping. Output CSV should use UTF-8 without BOM and CRLF.
Every cell is text. Preserve leading zeros and quotation marks.

relative_path is relative to inputs.family_root. Use forward slashes, no absolute
paths, drive prefixes, traversal, symlinks or targets outside the root.
Use exact actual type names, including spaces, quotes and case; no wildcard,
default or inferred type. Reject duplicate (path,type) rows, with Windows paths
compared case-insensitively. Reject case-only file collisions.

new_value must be nonblank after a whitespace-only check. Preserve nonblank
supplied text exactly. Compare exact text for NO_CHANGE. Whitespace-only old
values count as empty; old unset and empty string remain distinct preview states.
Malformed CSV, missing/extra columns, blank fields, duplicate rows and header-only
input block the run before writes. Unknown files/types are target-resolution errors
blocking the affected family, not unrelated valid families.

config/type_values.csv contains six approved Window codes. The approved 29-row
positive batch is tests/inputs/m06-five-positive.csv, with five original-derived
family type inventories confirmed by actual preview. Use matching independent
inputs; a CSV does not establish the inventory of an arbitrary family.
examples/type_values.synthetic.csv describes nonexistent adapter-only names;
never interpret them as actual Revit fixture metadata.

## Operations and isolation

Validate target definition compatibility before writes. Incompatible GUID, scope,
data type, nonshared definitions, formulas or non-writable targets produce CONFLICT.
One conflict blocks all modifications in that family. Mark other pending changes
SKIP with FAMILY_BLOCKED; unrelated families remain eligible.

- ADD: missing canonical definition, once per family.
- SET: explicit value assignment per requested type, including after ADD.
- NO_CHANGE: exact equal existing text.
- SKIP / PRESERVE_EXISTING: different nonblank text under default policy.
- SET: different text only with overwrite_existing=true.

Families with no ADD/SET must not be saved.
ADD coverage requirement: missing-parameter ADD requires explicit values for
every existing type, preventing new unassigned type values. Incomplete coverage or
no types blocks that family. Existing compatible parameters affect listed types
only; unlisted types stay unchanged. Actual inventories must be read from the selected file revision.

Capture source hashes, target identity, old-value status and policy in preview.
Recheck before writes; changed inputs invalidate preview and confirmation.
Use one Transaction per family. Save independent output only after successful
commit; never overwrite sources or existing outputs. Reopen output and verify
GUID/Text/Type/group and assigned/preserved values. Restore
Application.SharedParametersFilename in finally on success, failure and cancellation.

Operations are separate from terminal family results:
COMMITTED_SAVED_VERIFIED, NO_CHANGE, SKIPPED, CONFLICT, ROLLED_BACK, SAVE_FAILED,
VERIFY_FAILED, CANCELLED, ERROR. Record reasons and actual lifecycle statuses.
Commit alone is not saved or verified success. Already-open user documents are
skipped without modification or closure. Uncertain ownership/rollback/closure
requires a safety stop rather than continuing unsafe processing.

Idempotency means rerunning on verified outputs as a new input root: satisfied
targets produce NO_CHANGE without save. Reprocessing unchanged originals is not
the idempotency test.

## Execution roots and report reference

Dry preview accepts project-relative safe input paths. Confirmed execution is
restricted by the button to sample-models/02-working-families or an outputs/
input root. execution.output_root must remain outputs. Absolute machine paths
are not valid JSON/CSV input paths.
Current headers and recovery behavior are documented in OPERATIONS.md.
P05 export metadata is consumed by audit.py without importing the producer's code;
retain the versioned P05_EXPORT_CONTRACT_v1.md snapshot unchanged.
