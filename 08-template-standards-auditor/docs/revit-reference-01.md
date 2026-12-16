# First real reference audit

Evidence: tests/evidence/revit-reference-01/.
Run ID: ba8b6af3-2e88-4236-b654-53f673c60867.
Date: 2026-12-15, America/New_York.
Execution: REVIT_EXECUTED. Reference acceptance: FAIL.

## Actual result

Extraction completed. Counts: PASS 10, MISSING 2, MISMATCH 0, EXTRA 7,
NOT_EVALUATED 1, ERROR 0. Evaluated denominator 12; compliance 10/12 = 83.33%.
The unevaluated rule is excluded from that percentage. This is not full reference acceptance.

All eight configured template findings passed:
RES_ARCH_Floor_Plan (presence, Medium, scale 100);
RES_ARCH_Construction_Plan (presence, Fine, scale 50);
RES_COORD_3D (presence, Fine).

RES_Doors_QA passed presence and Doors category. Its rule is unsupported by the current
reader and is NOT_EVALUATED. The Cloud reader accepts a direct single-rule filter only.
The actual filter tree type was not exported; a wrapper is a hypothesis, not a verified cause.

RES_Walls_Exterior is MISSING in the extracted inventory.
Shared GUID f19af914-3a22-451e-b58d-4f82c4903b87 (Portfolio_ContentCode) is MISSING.
The binding inventory has no shared binding rows. Neither result proves whether the issue
is saved model content, document selection or extraction. Check the active model/UI first.

The seven informational extras are Interior, Architectural Plan,
Architectural Presentation 3D, Export to Civil Engineering, Site Plan,
Structural Foundation Plan and Structural Framing Plan.
They do not explain the two missing requirements or the unevaluated rule.

## Evidence limits

The screenshot shows pyRevit 7.1.0.26319+1907. Revit 2024.3 is the configured environment;
the exact Revit and IronPython runtime versions were not exported in this run.
The document label revit-reference was entered by the user; the command does not record
the actual source path. The label alone cannot independently establish model identity.
The active-document modification-state guard did not raise an error; before/after flags
and closed-file hashes were not exported and remain separate acceptance evidence.

summary.json inventory_sha256 matches the preserved inventory bytes.
summary.json standard_sha256 matches config/revit_template_standard.json.
The supplied screenshot and all six original output files are retained unchanged.
evidence_manifest.json records original file SHA-256 values and these limitations.
The review checkout SHA is not a captured runtime code fingerprint.

## Next local action

Confirm reference.rvt is active. Open View > Filters and check whether
RES_Walls_Exterior appears. Do not add it until confirming this is the intended reference.
Then inspect Manage > Project Parameters for Portfolio_ContentCode and its shared binding.
For RES_Doors_QA, capture the actual filter structure before changing normalization code.
After any correction, create a new run folder; never overwrite this first-run evidence.
Target execution and repeatability are still NOT_RUN.
