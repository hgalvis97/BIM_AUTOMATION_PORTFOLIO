# Data contract v1.0

Frozen for initial synthetic Cloud development. Breaking changes require a schema version
increment, migration note and regenerated expected fixtures. This is not Revit evidence.
JSON Schemas use draft 2020-12 for development tooling only. Runtime validation must use
IronPython-compatible standard-library code, without a schema package dependency.

## Inputs and identities

config/template_standard.json defines the standard; the two schemas define structure.
tests/fixtures/synthetic_*_inventory.json contains invented normalized inputs.
JSON is UTF-8 without BOM. Reject unknown fields, duplicate object members, duplicate keys
within collections, inconsistent derived keys and unsupported versions.
The parser must not silently retain the last duplicate member.
Schemas alone cannot enforce all semantic requirements below.

Template key: exact name + "|" + view_type (FloorPlan or ThreeD).
Filter key: exact name. Shared parameter key: lowercase canonical GUID.
Same-name different-GUID parameter => MISSING plus EXTRA; never match by name.
Same-name different-view-type template => MISSING plus EXTRA.
Names retain case/whitespace; reject empty names and the reserved "|" separator.
Document key is an explicit fixture/user label, not a path or ElementId.
Category arrays are sorted unique BuiltInCategory symbolic names, not localized labels.
Require keys to match their identity derivations.

## Compared fields

Templates: properties.scale (positive integer, FloorPlan only) and detail_level
(Coarse/Medium/Fine). ThreeD has no scale.
These represent controlled template properties. If a required property is uncontrolled or
unreadable, omit the component, mark its collection partial and add a keyed error.
Never substitute a default. Unconfigured properties are outside scope.

Filters: category set and one normalized rule. v1 supports string_equals on
ALL_MODEL_INSTANCE_COMMENTS with literal value and case_sensitive=false.
Compare the normalized configuration structurally, preserving literal string case.
This compares definitions, not matching element counts.
A single-rule wrapper may be normalized only after local verification.
Compound/inverted/other rules are unsupported.
Inventory rule_status is supported with rule object, or unsupported/error with rule=null.
A rule extraction error must also appear in errors.
The synthetic EXT comments convention is not evidence of exterior wall function.

Shared parameter: GUID, name, instance/type binding, exact category set and data_type=text.
Non-shared parameters cannot satisfy a shared GUID requirement.
Verify Revit text mapping locally. Parameter group is documented manually, not compared.
The supplied GUID is synthetic and not known to be bound in reference.rvt.

Template filter associations/graphics, parameter groups, system families, units and
schedules are outside automated v1 comparison.

## Completeness and failures

extraction_status and collection_status use complete/partial/error.
Complete extraction requires every collection complete and no errors.
Each error has component_kind, nullable component_key, code and message.
Only complete collections establish absence as MISSING. Absent expected components in
partial/error collections yield NOT_EVALUATED presence.
A keyed error invalidates its component: NOT_EVALUATED presence, suppress fields.
A collection-wide error has component_key=null and invalidates that collection.
Intact observed components in partial collections remain independently evaluable.
Document-wide errors invalidate all component judgments and yield ERROR.
Invalid input/configuration or unusable document => ERROR, never empty success.
ERROR uses component_kind=document, component_key=document_key, rule_id=input or extraction.

## Findings

Emit presence per required component.
Present/evaluable => PASS presence, followed by configured fields:
- template: properties.scale when configured, properties.detail_level;
- filter: categories, rule;
- project_parameter: name, binding, categories, data_type.

Missing => one MISSING presence, suppress subordinate findings.
Unsupported/error filter rule => NOT_EVALUATED rule; independent fields may pass.
Reliable extra identity => one EXTRA presence.
Categories compare as sets; scalars compare with exact types; never compare ElementIds.
Sort by document_key, component_kind, component_key, rule_id.
Results: PASS, MISSING, MISMATCH, EXTRA, NOT_EVALUATED, ERROR.
Severity: PASS/EXTRA=INFO, MISSING/MISMATCH/ERROR=ERROR, NOT_EVALUATED=WARNING.
Compliance: PASS/(PASS+MISSING+MISMATCH) over required evaluated findings.
Exclude EXTRA/NOT_EVALUATED/ERROR; zero denominator=null. Show all six counts.
Compare compliance only with equal standard version/coverage; missing field suppression
changes the denominator.

## CSV outputs

Comma, UTF-8 BOM for Excel reports, CRLF, RFC 4180 quoting, invariant numbers.
Repository fixture CSV uses UTF-8 without BOM.
Report textual cells are JSON string tokens; numbers/booleans/null remain JSON tokens.
Objects/arrays use compact canonical JSON with sorted object keys.
Decode CSV then JSON for typed values. This separates null/empty strings and prevents
bare formula-like names in exported spreadsheet cells.

template_findings.csv:
audit_run_id,document_key,component_kind,component_key,rule_id,expected,actual,result,severity,message

Presence uses expected/actual true/false; unreadable actual=null with diagnostic.
EXTRA presence uses expected=false,actual=true. Other values are typed properties.
Messages/run IDs are not stable test identities.

Inventory CSV common columns:
audit_run_id,document_key,component_key,provenance,extraction_status,collection_status,errors
template_inventory.csv adds: name,view_type,properties
filter_inventory.csv adds: name,categories,rule_status,rule
binding_inventory.csv adds: guid,name,binding,categories,data_type
Include applicable errors. JSON snapshots remain authoritative for empty collection states.

Expected fixture CSV uses ordinary RFC 4180 text, not JSON-cell report encoding:
document_key,component_kind,component_key,rule_id,expected_result,actual_status,evidence_kind
The expected matrix is an oracle, not a run. actual_status stays NOT_RUN until executed.

## Observed parameter types

The standard requires text, but observed inventory data_type permits another nonempty type
token so an actual wrong type can yield MISMATCH. Use text for verified text mappings;
otherwise preserve the stable Revit data-type identifier prefixed with "revit:".
Do not guess the mapping. If type extraction fails, use a keyed error and partial collection.

## Provenance clarification - 2026-12-15

The standard schema additionally accepts MANUAL_REPORTED: an actual candidate standard
assembled from manual instructions/user confirmation and partial UI evidence, without
independent extraction. SYNTHETIC remains invented test data; REVIT_VERIFIED is reserved
for reconciled real settings. This additive schema clarification leaves comparison
identities/fields and synthetic fixtures unchanged. Loaders must accept all three tokens
and retain them; provenance is evidence metadata, not a conformity result.
The real configuration is config/revit_template_standard.json.
tests/revit_expected_results.csv contains a scoped 35-row expected matrix, not run results.
Default Revit extras must still be reported; compare the manual matrix as a required subset.

## M01 extraction-state invariants

Incomplete collection states require component/collection diagnostics unless a document
failure explains them. A complete collection cannot carry extraction errors.
Collection status error requires a collection-wide diagnostic (null key), not only one
component error. Partial extraction requires at least one incomplete collection and no
document-wide failure. Document failures require extraction_status=error and a null or
matching document key. Extraction error without a document diagnostic requires every
collection to have failed.

A filter rule_status=error requires an applicable diagnostic and a non-complete filter
collection. Under the keyed-error policy that component cannot be treated as conforming.
rule_status=unsupported with null rule can remain in a complete inventory and does not
require an error diagnostic: it is explicitly unevaluated coverage.
Inventory non-text types must use revit:<nonempty stable type identifier>, as specified
above; this supports a future MISMATCH instead of discarding a readable wrong type.
Validators reject invalid data rather than silently sorting, renaming or repairing it.

## Active Cloud implementation clarification

The recovered comparator retains an explicitly observed filter with rule_status=error:
its keyed RULE_ERROR diagnostic invalidates rule evaluation while presence/categories can
remain evaluable. Other keyed errors still invalidate component presence.
This exception is documented in the original MILESTONE_REVIEW.md and supersedes the
stricter earlier local M01 note for that retained-rule case only.
Live runs accept MANUAL_REPORTED candidates and preserve standard_provenance in summary;
they do not upgrade the candidate to REVIT_VERIFIED or accept SYNTHETIC live standards.

Actual Revit diagnostic now supports normalization of non-inverted single-child AND wrappers only. This preserves the documented single string-equals rule semantics; compound AND/OR and inverted rules remain unsupported. See docs/revit-filter-diagnostic-01.md.
