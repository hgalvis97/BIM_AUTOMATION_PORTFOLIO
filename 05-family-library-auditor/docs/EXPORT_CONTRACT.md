> Current implementation update (2026-12-13): M02 identity review and M03–M05 code are implemented; M06 acceptance preparation is available in [the milestone review guide](MILESTONE_REVIEW.md). Earlier descriptions of unimplemented features below are historical baseline context. New live Revit acceptance remains NOT_RUN; M02 historical acceptance remains PARTIAL.

# Audit export contract v1.0.0

Frozen header/key conventions for later M05 implementation. **No audit exporter or generated audit dataset exists in M01.** M00 CSV fixtures are inputs and must not be presented as produced audit tables.

## Headers

```text
families.csv:
audit_run_id,library_id,file_id,content_hash,relative_path,internal_family_name,category_key,type_count,scan_status,error_code
family_types.csv:
audit_run_id,file_id,type_key,type_name
family_parameters.csv:
audit_run_id,file_id,parameter_key,name,shared_guid,binding,data_type,storage_type
family_values.csv:
audit_run_id,file_id,type_key,parameter_key,value,unit,value_status
findings.csv:
audit_run_id,file_id,target_key,rule_id,result,severity,expected,actual,message
```

CSV uses UTF-8 without BOM, comma separators, CRLF record endings and standard double-quote escaping. Numeric fields use invariant decimal notation without thousands separators. Text is preserved; nonblank validation trims a separate comparison value. All fields serialize as text; IDs/hashes are never numeric. Empty CSV cells represent unavailable metadata unless disambiguated by value_status. Zero type_count is an observed zero, not an unknown count; unknown counts use empty cells.

## Identity and relationships

- audit_run_id: newly generated UUID for one execution; shared by all tables and the manifest.
- library_id: explicit stable logical library ID, not an absolute path or a renamed output directory.
- relative_path: library-relative forward-slash path; no leading slash, traversal or absolute paths. MVP scanning yields basenames. file_id is SHA-256 of UTF-8 `library_id + newline + relative_path.lower()`. Paths must be unique case-insensitively; discovery rejects collisions.
- content_hash: lowercase SHA-256 of actual source bytes. It identifies a revision, not a family identity.
- type_key: `type:` followed by the actual type name. Unique within one run/file revision; do not infer a cross-file identity from the name.
- parameter_key: `shared:` plus lowercase GUID for shared definitions. Otherwise use `local:` plus the document-local FamilyParameter ID as invariant decimal text. These IDs are local to the scanned file revision and never global identifiers. Preserve duplicate names without merging distinct definitions.
- target_key: `file` for file errors or family-level checks; otherwise the actual type_key for type-specific findings. rule_id refers to the validated configuration or `FILE_OPEN_ERROR` for file-open errors.

The family table key is (audit_run_id, file_id); types and parameter definitions add their local key. Values refer to those type/parameter keys and emit at most one row per combination. Different source revisions belong to different runs. The manifest records schema_version 1.0.0, standard_id/version, audit_run_id, library_id, UTC start/end timestamps, counts and output filenames. Datetimes use ISO 8601 UTC with a Z suffix.

## Values and outcomes

binding: type or instance. data_type uses normalized metadata, with Text for the current required parameter. storage_type uses String, Double, Integer, ElementId or None. Unsupported/unknown metadata is not silently replaced with an expected value.

value_status: present, unset, missing, unsupported or error. A known empty string is `value=""` with present status; unset is unavailable with unset status. Nonstring numeric values use invariant text. unit is empty for text, mm only for a known converted length, or an explicitly documented unit; do not infer a quantity from a display label. Instance defaults are not emitted as placed-instance observations.

scan_status: COMPLETED, ERROR, SKIPPED_ALREADY_OPEN, SKIPPED_INCOMPATIBLE or CANCELLED. It describes processing, independently of standards findings. result: PASS, FAIL, REVIEW, NOT_APPLICABLE or ERROR. severity: ERROR for the current seven failed standards checks; execution-error codes are distinct from the fact that a rule has ERROR severity. Successful evaluation must not imply missing checks ran.

File discovery records every selected file, including errors/skips/cancellation, with reconciled terminal totals. Invalid files have no fabricated type/parameter/value rows. Standards prerequisites and per-target cardinality follow CONFIGURATION.md. Public artifacts must not expose absolute private paths or raw confidential exception data.

Breaking header, identity or enum changes require a new schema version and migration note. Local Revit acceptance must verify actual exported data before downstream projects treat this as a verified producer contract.
