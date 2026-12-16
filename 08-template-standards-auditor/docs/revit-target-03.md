# Third target execution

Run: c65be367-61f9-40ac-8232-45263e880caa.
Evidence: tests/evidence/revit-target-03/.
Actual counts: 9 PASS, 2 MISSING, 4 MISMATCH, 8 EXTRA, 0 NOT_EVALUATED, 0 ERROR.
Extraction complete; label revit-target. Expected fixture acceptance: FAIL.

Template identities are now correct: Construction is absent; Floor Plan is present,
scale 200. One unintended difference remains: Floor Plan detail level is Fine rather
than the required Medium. This adds a fourth MISMATCH and removes one expected PASS.
The intended six deviations otherwise align with the prepared fixture contract.
Do not alter the oracle or scale to conceal this additional difference.

Next: in target only, set RES_ARCH_Floor_Plan Detail Level=Medium, retain Include and
scale 200, confirm both dialogs, save and rerun. Expected counts: 10 PASS, 2 MISSING,
3 MISMATCH, 8 EXTRA (including the deliberate extra and default extras), 0 NOT_EVALUATED,
0 ERROR. Match individual finding identities, not only aggregate counts.
The original report/screenshot is preserved. Models were not changed by documentation.
