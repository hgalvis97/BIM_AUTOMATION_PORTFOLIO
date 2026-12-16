# Revit Template Standards Auditor

Revit 2024.3, English UI, pyRevit 7.1, IronPython.
Read-only MVP: templates, filters, shared project bindings, comparison and CSV reporting.

The original Cloud implementation was recovered from Project08.bundle at b375462.
M01/M02 pure testing is reported in the original MILESTONE_REVIEW.md.
M03/M04/M05 code is delivered. First reference execution is recorded; acceptance FAIL.
M06 is a prepared review/handoff, not completed project acceptance.

- [Cloud import and actual execution steps](docs/cloud-bundle-import.md)
- [Original Cloud milestone evidence](MILESTONE_REVIEW.md)
- [Manual models and six deviations](docs/test-environment.md)
- [Revit acceptance matrix](REVIT_INTEGRATION.md)
- [Data contract](docs/data-contract.md)
- [Development plan](PLAN.md)
- [Fixture hashes](tests/fixture_manifest.csv)

Reload pyRevit, then run VDC > Content Tools > Revit Template Standards Auditor.
Select config/revit_template_standard.json, label the model revit-reference or revit-target,
and choose outputs as the report parent. Every run creates a new p08-<run-id> directory.
The active Cloud command imports p08_contract.py (singular).
The older local p08_contracts.py remains preserved but is not used by that command.

Actual models use MANUAL_REPORTED standard provenance, kept visible in summary.json.
Never substitute the synthetic standard or treat manual preparation as executed evidence.
Expected real outcomes are in tests/revit_expected_results.csv; additional default extras
can be reported. No new synthetic fixtures are required for this local acceptance stage.
Use closed model hashes and the actual reports to complete acceptance before Project 09.

## Actual Revit evidence

Reference run 01 completed with 10 PASS, 2 MISSING, 7 EXTRA, 1 NOT_EVALUATED and 0 ERROR.
See docs/revit-reference-01.md. Target execution, repeatability and full acceptance remain
pending. Original report bytes and the screenshot are preserved under tests/evidence/.

Latest actual reference run: 19 required PASS, 7 informational EXTRA; zero MISSING,
MISMATCH, NOT_EVALUATED or ERROR. See docs/revit-reference-04.md.
Target validation, repeatability and final acceptance remain pending.
