# Family standards configuration

Use [family_standards.json](../config/family_standards.json) as the template. The command reads the selected JSON directly. The two Revit shared parameter definition files are references for content preparation and are not loaded by the auditor.

## Input contract

Save as UTF-8 with an optional BOM. The loader rejects duplicate, missing or unknown keys, non-JSON numeric constants, empty identifiers and outer whitespace in required text. Configuration errors stop processing before the folder prompt.

| Field | Contract |
|---|---|
| `schema_version` | Exactly `1.0.0` |
| `standard_id`, `standard_name`, `standard_version` | Stable policy ID, display label and version. Supplied standard is `residential-bim-content` version `1.0`. |
| `status` | Descriptive nonblank string. It does not enable checks or certify acceptance. |
| `category_scope` | `all_selected_input_families`. No category exclusions. |
| `parameter_definition` | One required shared Text parameter. See below. |
| `rules` | Each check exactly once, with a unique `rule_id`, supported `check`, matching `failure_finding` and `severity` of `ERROR`. |

The supplied `parameter_name` is `Portfolio_ContentCode`. Set `shared_guid` to a nonzero hyphenated GUID. The [canonical definition](../config/shared_parameters.txt) uses `f19af914-3a22-451e-b58d-4f82c4903b87`. The [conflict fixture](../config/shared_parameters_conflict.txt) uses `2a34579b-a651-42e1-ba25-6deb7bf530f6`. Preserve UTF-16 LE BOM, tab delimiters, TEXT, visible and user-modifiable flags of 1 and hide-when-empty flag of 0. Both use `definition_group` of `Portfolio_Standards`. This describes the definition file, separate from the Revit UI group.

Use JSON booleans for `shared_required` (true) and `allow_empty` (false). Fixed policy values are `data_type` = `Text`, `binding` = `type`, `family_ui_group` = `Identity Data`, `required_value` = `nonblank`, `value_scope` = `every_family_type` and `whitespace_policy` = `trim_before_nonblank_check`.

## Rule evaluation

| Check | Failure code |
|---|---|
| parameter_exists | MISSING_PARAMETER |
| parameter_is_shared | NOT_SHARED_PARAMETER |
| shared_guid_matches | GUID_MISMATCH |
| data_type_matches | WRONG_DATA_TYPE |
| binding_matches | WRONG_PARAMETER_SCOPE |
| family_ui_group_matches | WRONG_PARAMETER_GROUP |
| every_type_value_nonblank | EMPTY_VALUE |

The evaluator prefers a canonical GUID match. Otherwise it searches for the exact configured name to diagnose conflicts. It does not separately enforce the name when the GUID matches. Multiple candidates require REVIEW. Absence becomes FAIL only when the parameter list is complete and issue-free. Dependent checks without a target are NOT_APPLICABLE.

A nonshared parameter skips GUID comparison. Only type-bound Text parameters receive per-type nonblank checks. The comparison trims whitespace without modifying the recorded value. Unset or blank text fails. A missing observation, unreadable value or empty type list requires review. Additional findings remain visible even if the primary expected defect was found.

To adapt the standard, copy the JSON, change policy identifiers, parameter name, definition group or GUID as needed and increment the policy version. Keep the supported structure. Optional rules, additional required parameters and category-specific rules require [implementation changes](ARCHITECTURE.md).
