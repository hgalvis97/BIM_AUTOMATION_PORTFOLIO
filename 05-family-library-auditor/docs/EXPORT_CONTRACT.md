# Audit export contract 1.0.0

Each audit creates `outputs/<audit_run_id>/`. See the [mixed batch](../examples/sample-audit/manifest.json) for a complete example. Discovery and inspection alone produce no files.

## Import order

1. Require `manifest.json`, written last. Check schema version, exported filenames and existence of all seven files. Ignore incomplete directories. Check row counts rather than assuming that a file exists because it appears in the manifest.
2. Read `audit.json` for full records. Both JSON objects carry `audit_run_id`, `library_id`, `schema_version`, `standard_id`, `standard_version`, `started_utc`, `ended_utc` and `counts` by inspection status. Times use UTC ISO 8601 with Z. The manifest adds `row_counts` and `exported_filenames`.
3. Load the five CSV tables below and reconcile with `audit.json`. Its `families` array contains per-file lifecycle and compliance fields, `findings` and optional `inventory` with `types`, `parameters`, `values`, `issues` and `parameter_list_complete`. Missing fields are possible for skipped, cancelled or failed records. Check scan status even when partial inventory exists.

## Exact CSV headers

```text
families.csv
audit_run_id,library_id,file_id,content_hash,relative_path,internal_family_name,category_key,type_count,scan_status,error_code
family_types.csv
audit_run_id,file_id,type_key,type_name
family_parameters.csv
audit_run_id,file_id,parameter_key,name,shared_guid,binding,data_type,storage_type
family_values.csv
audit_run_id,file_id,type_key,parameter_key,value,unit,value_status
findings.csv
audit_run_id,file_id,target_key,rule_id,result,severity,expected,actual,message
```

CSV uses UTF-8 without BOM, CRLF, commas and doubled quotes inside quoted cells. Import identifiers as text. Use invariant decimal notation. Empty cells can indicate unavailable data. An observed zero type count differs from a blank count. Empty runs have header-only tables, empty counts and an empty families array.

## Identity and joins

- `audit_run_id` is a fresh UUID. Every table joins to a family by `(audit_run_id, file_id)`. The same `file_id` can occur in multiple runs.
- `file_id` is the lowercase SHA-256 hex digest of UTF-8 `library_id + "\n" + relative_path.lower()`. Use a stable logical library ID. The current relative path is a basename. Renaming a file or changing the library ID changes the key. Case-only collisions are rejected.
- `content_hash` identifies source bytes before inspection, when available. Verify `hash_after` and `preservation` in JSON before relying on a revision.
- Type and definition rows add `type_key` (prefix `type:` plus actual type name) and `parameter_key` (prefix `shared:` plus lowercase GUID or `local:` plus local decimal parameter ID). Local IDs are document-specific.
- Values reference both keys within a run and file. Require unique combinations. `target_key` is `file` or a type key. A finding uses a configured rule ID or an execution error code. Filter by `result`, since severity is configured even on passing checks.

## Values and outcomes

Binding is `type` or `instance` when known. Storage names include String, Double, Integer and ElementId. The data type is Text or an API type ID. Known lengths use `mm`. Other doubles use `revit_internal:<spec ID>`. Text has no unit. Element IDs have meaning only in the source document.

The reader emits `present`, `unset`, `unsupported` and `error`. A present empty string is a blank observation. A missing row is not a known empty value. Reserve `missing` for unavailable observations. The compact [example projection](../examples/controlled_content_codes.csv) uses `missing_parameter` for an absent definition. This label is specific to that derived example.

Inspection uses COMPLETED, ERROR, SKIPPED_ALREADY_OPEN, SKIPPED_INCOMPATIBLE or CANCELLED. Rule results are PASS, FAIL, REVIEW, NOT_APPLICABLE or ERROR. Aggregate compliance prioritizes ERROR, then FAIL, then REVIEW. Otherwise at least one PASS is required for PASS. No findings yields REVIEW. A cancelled row may omit close and hash fields. Use the [rule contract](CONFIGURATION.md) to interpret dependencies.

## Portfolio consumers

| Consumer | Intended interface |
|---|---|
| Project 06 | Standard ID/version, [configuration](../config/family_standards.json), rule IDs, findings and targets |
| Project 10 | Relative path, revision hash, metadata, types and definitions |
| Project 11 | Manifest, normalized CSVs and JSON for provenance and reporting |

These boundaries are planned integrations. End-to-end consumer compatibility remains unverified. Consumers should read versioned files without importing the Revit runtime. Changes to headers, identity rules or enumerations require a new schema version and migration notes. Review free text and metadata before distributing any export.
