# Project 08 Cloud delivery recovered locally

Date: 2026-12-15 (America/New_York).
Source: Project08.bundle, 23,104 bytes.
Bundle SHA-256: 2290e9df488cf12ced45b1f4cca61a6f62075d020427c46657c40948abec9abb
Bundle verification: passed; prerequisite 19401189deadafd32e71524214fae74261042adb is present.
Cloud head: b375462579957839f1853d778bc94f8da56b6e2a.

## Original Cloud milestones

| Milestone | Original commit | Cloud state |
|---|---|---|
| M01 | 1f6e2b2 | Contract validation; pure tests reported |
| M02 | 759234c | Comparison/CSV; pure tests reported |
| M03 | 7aee06b | Template/filter extraction; local Revit acceptance pending |
| M04 | 92a92dc | Shared binding extraction; local Revit acceptance pending |
| M05 | 81f7784 | Active-document pyRevit command; local acceptance pending |
| M06 | b375462 | Milestone review/handoff prepared; acceptance blocked |

The 15 original code/test/review files were recovered from the Cloud tree without a
branch merge. Current models, configuration, manifest and newer preparation documents
were preserved. MILESTONE_REVIEW.md is the original Cloud evidence record; its historical
preparation statements do not override the current docs/test-environment.md.

A separate local M01 implementation (p08_contracts.py and test_contracts.py) was already
published as 3fd31d7 before this bundle was located. It remains preserved for traceability.
The active Cloud command imports p08_contract.py (singular); it does not use p08_contracts.py.
The newer unpublished local prototype was moved into ignored outputs/local-prototype-before-
cloud-import-* and is not part of the active extension or this publication.

## Minimal compatibility adjustment

The delivered bundle predates the actual manually prepared standard.
p08_contract.py now accepts MANUAL_REPORTED for standards only, and p08_report.py allows
it in live audit runs while still rejecting SYNTHETIC. summary.json records
standard_provenance. This retains the true evidence label rather than upgrading it to
REVIT_VERIFIED. No model configuration, comparison rule or extraction logic was rewritten.
Manual candidate acceptance still needs UI/report reconciliation.

No new synthetic fixtures were authored and no simulated API tests were run for this import.
Local checks: source parsing, real standard validation and preserved fixture hashes.
Actual Revit execution and acceptance remain NOT_RUN.

## Next actual Revit run

The Project 08 src search path has been added to pyRevit; all earlier paths are retained.
1. Reload pyRevit, open reference.rvt, and activate that document.
2. Run VDC > Content Tools > Revit Template Standards Auditor.
3. Select config/revit_template_standard.json.
4. Enter document label revit-reference.
5. Select this project's outputs directory as the report parent.
6. Keep the alert and resulting p08-<run-id> folder. It contains summary.json,
   inventory.json, template_findings.csv and the three inventory CSVs on readable input.
7. After reconciling reference, repeat on target.rvt with label revit-target.

The expected matrix is tests/revit_expected_results.csv. It specifies 19 required PASS rows
for reference and, for target, 10 PASS, 2 MISSING, 3 MISMATCH and 1 deliberate EXTRA.
Other default Revit extras can appear. Existing unsupported rule wrappers remain visible
as NOT_EVALUATED; do not change their handling before observing the actual report.
Close models without additional edits before checking final source hashes.

## Import check outcomes

Eight active/historical Python source files parsed on the local CPython 3.12.3 interpreter.
The recovered loader accepted the real MANUAL_REPORTED configuration and actual shared GUID.
No Revit/API execution or mock inventory was performed.
Closed reference/configuration resources could be hashed; target.rvt was open in Revit
during the final check, so its current disk hash is deferred until close.
No import operation wrote to either RVT. Do not infer in-memory equality from disk metadata.
