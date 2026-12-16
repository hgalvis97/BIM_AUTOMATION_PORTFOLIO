# M01 - Contract loading and validation

Implementation: COMPLETE.
Local pure validation: PURE_TESTED on CPython 3.12.3 bundled with pyRevit.
IronPython runtime: NOT_RUN.
Revit API/integration: NOT_RUN.
No comparator, report exporter, Revit extractor or pyRevit button was implemented in M01.

## Public functions

src/TemplateAuditTools.extension/lib/p08_contracts.py exports:
- load_standard(path), load_inventory(path): read UTF-8 JSON files.
- loads_standard(text), loads_inventory(text): parse JSON text.
- validate_standard(data), validate_inventory(data): validate dictionaries without mutation.

Functions return the validated dictionary, preserving names/provenance.
ContractError (ValueError) exposes code, path and message.
Errors propagate to callers; the future reporting layer must convert them to ERROR findings,
never catch them as an empty conforming inventory.
No external dependencies or Autodesk/pyRevit imports are used.

## Acceptance and evidence

Prepared fixture inputs:
config/template_standard.json, config/revit_template_standard.json,
tests/fixtures/synthetic_reference_inventory.json and synthetic_target_inventory.json.

Executed from repository root using the bundled CPython 3.12.3 executable:
python 08-template-standards-auditor/tests/test_contracts.py -v

Result: 29 tests passed, 0 failures, 0 errors.
These are loader/validator tests, not execution of the comparator or Revit.
The executable was selected explicitly by its local installation path; no interpreter
or package was installed. Bytecode generation was disabled for the run.

Coverage includes accepted fixture/provenance preservation, no mutation, duplicate JSON
members (including escaped member names), malformed JSON, non-finite constants, BOM,
UTF-8/read failures, versions, field sets, duplicate/derived identities, GUIDs, scale
types, category ordering/uniqueness, unsupported rules, type mismatch representation,
partial/collection/document failure diagnostics and empty complete inventory handling.

## Compatibility and remaining checks

Runtime code uses Python 2.7-compatible syntax, io, json and re.
CPython success does not prove IronPython compatibility. Execute this same pure suite
with the actual IronPython runtime when available, then run Revit acceptance separately.
Models, hashes and expected audit outcomes were not changed by this milestone.
M02 comparison/export remains pending; existing expected-results matrices stay NOT_RUN.
The milestone commit can be found by its message:
feat(p08): load and validate standards and inventory contracts
