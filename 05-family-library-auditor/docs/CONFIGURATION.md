# Family standards configuration contract v1.0.0

Source: [config/family_standards.json](../config/family_standards.json). This is a declarative contract for future implementation, not an implemented validator or an audit result.

## Structure

| Field | Type | Meaning |
|---|---|---|
| schema_version | string | Configuration shape: `1.0.0` |
| standard_id | string | Stable ID: `residential-bim-content` |
| standard_name | string | Display name: Residential BIM Content Standard |
| standard_version | string | Requirement version: `1.0` |
| status | string | Definition exists; implementation and Revit verification pending |
| category_scope | string | `all_selected_input_families`: every explicitly selected family, without a category filter |
| parameter_definition | object | Common expected definition, scope, group and value policy |
| rules | array | Seven distinct checks with unique rule IDs and failure codes |

`parameter_definition` requires a parameter name, valid canonical shared GUID, `shared_required: true`, definition-file group, Text data type, `binding: type`, Identity Data family UI group and `allow_empty: false`. `required_value: nonblank`, `value_scope: every_family_type` and `whitespace_policy: trim_before_nonblank_check` specify value evaluation. These are declarative expectations; they do not edit a family or impose Revit constraints.

The original definition group is distinct from the group shown in Family Types. Text, type and Identity Data are normalized semantic values. The future Revit reader must use stable metadata identities to implement them without depending on translated UI labels.

All checks use the common `parameter_definition`; there are no category-specific overrides. Selecting the test input library excludes originals, backups and other local files by workflow, not by category. Unknown category metadata must not silently bypass these rules.

## Check semantics and findings

| Check | Failure finding |
|---|---|
| parameter_exists | MISSING_PARAMETER |
| parameter_is_shared | NOT_SHARED_PARAMETER |
| shared_guid_matches | GUID_MISMATCH |
| data_type_matches | WRONG_DATA_TYPE |
| binding_matches | WRONG_PARAMETER_SCOPE |
| family_ui_group_matches | WRONG_PARAMETER_GROUP |
| every_type_value_nonblank | EMPTY_VALUE |

Missing parameters produce a missing finding; downstream identity/type/value checks have no target and must not add misleading failures. A nonshared parameter cannot satisfy shared identity. GUID conflicts must be diagnosed by the canonical GUID and same-name candidate, not treated as a successful name match. Do not read instance defaults as required type values; wrong scope must be reported distinctly. Unknown/unsupported metadata or read errors must not yield PASS.

`severity: ERROR` means a standards failure is serious; it is separate from execution status. Standards violations result in FAIL, while FILE_OPEN_ERROR is a file-level execution ERROR. NONE / PASS means all applicable checks were actually evaluated successfully. An invalid file cannot be evaluated as a family and must not receive parameter-missing findings. Future reporting must distinguish unavailable checks from PASS and reconcile file-level and per-type findings.

The six expected cases assume only the deliberate condition under test; extra real violations must be recorded rather than hidden to force that expectation. Their exact saved targets remain pending independent Revit verification.

## CSV contracts

All new CSV files use UTF-8, comma delimiters, standard double-quote escaping, a header row and invariant decimal integers for byte sizes. Paths are forward-slash project-relative paths. SHA-256 values are 64 lowercase hexadecimal characters for actual bytes at inspection time.

- [expected_results.csv](../tests/expected_results.csv): six controlled/invalid fixtures. `expected_finding` and `expected_status` are planned outcomes; `actual_status` remains NOT_RUN. Type counts, values and affected types are PENDING_LOCAL_VERIFICATION until observed. Evidence paths may be empty when unavailable.
- [fixture_manifest.csv](../tests/fixture_manifest.csv): eleven unique IDs and relative paths, exact filename, reported category, role, intended condition, actual byte size and hash. `category_verification` separates reported labels from verified metadata; the invalid file has NOT_APPLICABLE category. `hash_status` is HASHED for every row.
- [fixture_inventory.csv](../tests/fixture_inventory.csv): every current file under sample-models, classified as SELECTED_FIXTURE, REVIT_NUMBERED_BACKUP or UNEXPECTED_REVIEW. It is an inventory, not authorization to publish files.

Original manifest rows use BASELINE_ONLY and have no implied standards result. The invalid fixture contains text and uses FILE_OPEN_ERROR. Rehash after saving any fixture; never claim an old manifest represents later bytes.

## Migration from the draft

This replaces the `0.1.0` draft with empty rules and introduces the named residential standard, explicit shared/nonempty policies and check definitions. No configuration loader has shipped, so no executable migration is required. Future loaders must reject unknown schema versions and malformed or contradictory rules. `examples/family_selection.json` remains historical evidence; `tests/fixture_manifest.csv` is the current file snapshot. The former example expectations now point to the authoritative matrix under tests.
