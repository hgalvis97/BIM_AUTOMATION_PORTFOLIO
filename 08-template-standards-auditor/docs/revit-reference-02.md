# Second real reference audit

Run: 8fc8af31-329c-427a-9288-6f5a50d77676.
Evidence: tests/evidence/revit-reference-02/.
Execution: REVIT_EXECUTED. Reference acceptance: FAIL.

Extraction complete. Actual counts: 12 PASS, 1 MISSING, 2 NOT_EVALUATED,
7 EXTRA, 0 MISMATCH and 0 ERROR.
Evaluated compliance: 12/13 = 92.31%; both unevaluated rules are excluded.

RES_Walls_Exterior is now present and its Walls category passes.
RES_Doors_QA and RES_Walls_Exterior rule fields remain NOT_EVALUATED: the current
reader did not normalize either rule. Actual API tree types were not exported;
the root cause is not yet verified.

Shared parameter GUID f19af914-3a22-451e-b58d-4f82c4903b87 remains MISSING.
Verify the binding in the active reference document before changing extraction code.

Original reports/screenshot and their hashes are preserved. The prior run is retained.
Source path, runtime version/fingerprint and before/after modification flags were not
exported. The model has saved changes in Git; fixture hash refresh is deferred until
reference preparation is reconciled and the document is closed.
Target execution and repeatability remain pending.
