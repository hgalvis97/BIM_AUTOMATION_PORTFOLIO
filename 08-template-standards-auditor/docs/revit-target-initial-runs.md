# Initial target executions

Original output sets:
- revit-target-01: 795c470f-5504-4f7c-b69a-0ad0cd139630.
- revit-target-02: a6856c46-f2e0-4ef0-aae7-6a2db7187f34.

Execution: REVIT_EXECUTED. Expected fixture acceptance: FAIL.
Both runs completed with 10 PASS, 2 MISSING, 3 MISMATCH, 8 EXTRA,
0 NOT_EVALUATED and 0 ERROR; evaluated compliance 10/15.
Identical aggregate counts do not establish component-level acceptance.

Run 01 used document_key=revit-reference despite being reported as the target.
Run 02 corrected the label to revit-target. Original outputs were not relabeled.

Actual run 02 differences:
- RES_ARCH_Floor_Plan is missing.
- RES_ARCH_Construction_Plan is present, Fine, scale 200.
- RES_Doors_QA rule literal is CHECK instead of REVIEW.
- RES_Walls_Exterior is missing.
- Portfolio_ContentCode categories contain Doors only.
- RES_EXTRA_3D is extra.

The prepared matrix requires Construction absent and Floor Plan present,
Medium, scale 200. The other deviations match.
The run 02 manifest records row-by-row checks. The oracle was not changed.

Next, only after confirming target.rvt is active:
rename the remaining RES_ARCH_Construction_Plan to RES_ARCH_Floor_Plan,
set Detail Level=Medium, retain View Scale=200 and Include controls.
Construction must be absent. Save and rerun with label revit-target.
Do not alter reference or other target deviations.

Source identity is user-reported, not an independently captured file path.
Target acceptance and repeatability remain pending. Failed attempts are preserved.
