# Project 04 test plan

The acceptance criteria and expected outcomes in [MASTER_GUIDE.md](MASTER_GUIDE.md), sections 10 and 11, are authoritative. Record results in [VALIDATION_LOG.md](VALIDATION_LOG.md); preserve failures and distinguish fixtures, static review and Revit evidence.

| Phase | Test IDs | Validation |
|---|---|---|
| M00 | PRE-01 to PRE-04 | Repository, versions/runtime, isolated model and extension strategy |
| M01 | DISC-01 to DISC-06 | Loading, independent counts, multi-select, unsupported categories and safe exits |
| M02 | RULE-01 to RULE-10 | Seeded Mark issues, dimensions, type/read states, duplicate scope and reconciliation |
| M03 | REP-01 to REP-03; CSV-01 to CSV-05 | Counts, navigation, complete safe CSV, cancellation and file errors |
| M04 | SAFE-01 to SAFE-09 | Read-only behavior, faults, partial coverage, cancellation and deterministic results |
| M05 | CFG-01 to CFG-05 | Profiles, rule selection and invalid configuration |
| M06 | REL-01 to REL-05 | Clean install, earlier tools, truthful documentation and authorized release |

## M00 manual procedure

1. In Revit, open About and record the active version. Inspect pyRevit About/runtime details and record the actual IronPython version. Expected: target Revit 2024.3 and pyRevit 7.1 with a confirmed IronPython engine; investigate differences before coding.
2. Open `sample-models/smart-qa-test.rvt`. Expected: a usable isolated project copy; the source sample remains unchanged. Record a sanitized model label.
3. Inspect pyRevit custom extension directories and confirm the existing Project 01/02/03 paths remain registered. Check existing tools load; no Project 04 button is expected yet.
4. Capture `00-environment-versions.png` if it supports version/runtime evidence. Add only real, reviewed screenshots to `screenshots/` and link them once present.
5. Review branch choice and outstanding prerequisites. Approve M00 and M01 explicitly when satisfied.

M00 was approved by the user on 2026-11-29. Tests of pure rules and serialization will accompany their implementation.

## M01 manual validation

Use only the isolated `sample-models/smart-qa-test.rvt`. Record expected/actual counts, model scope, observation and evidence per DISC test. Do not assume the historical 16-door count applies.

1. **DISC-01 — Load.** Add this project's `src/` directory to pyRevit custom extension directories, preserving all prior entries. Save and reload. Expected: coffee-cup **VDC > Quality Control > Smart QA** button, no load errors, previous buttons still visible. Run Smart QA. Expected: successful `smartqa` package import, inventory and selector. Capture `01-button-loaded.png`.
2. **DISC-02 — Count.** Record Doors and Windows counts from output. Compare with an independent Revit schedule/list of instances using equivalent phase, design option, group and link scope; loaded unused types add no instances. Expected: counts agree; investigate and document discrepancies rather than changing expected results. Capture `02-category-inventory.png` and record independent count evidence. No model modification by the button.
3. **DISC-03 — Select.** Select Doors and Windows if both exist; click **Confirm Categories**, dismiss the final notice and review output. Expected: exact selected categories, IDs and counts, total equal to their sum, explicit statement that no QA rules ran. Repeat selecting only one category. Capture `03-multi-category-selection.png`.
4. **DISC-04 — Support.** Verify other model categories with instances appear as `Not supported` in inventory and do not appear in the selector. Doors/Windows show `Planned: M02` under Audit Support. Expected: only these two categories can be selected, with no promise of already implemented QA rules. Record actual category examples and any unexpected internal entries.
5. **DISC-05 — Cancel.** Run again and close/cancel the selector, then repeat with no checked items if possible. Expected: `Selection cancelled or empty`, no Selected Categories confirmation, no audit and no CSV. Discovery cancellation is also supported, although short scans may finish before a click.
6. **DISC-06 — Edge case.** In a separate blank project without Doors/Windows instances, run the button. Expected: informative inventory (if other eligible instances exist) and `No supported categories found`, no selection or fake PASS. For a family document, record the rejection or whether pyRevit disables the button. Return to the dedicated sample afterwards. Capture `04-discovery-edge-case.png`.

Screenshots should omit account details and sensitive project information. Store only real reviewed images in `screenshots/`; link them in the validation log after they exist. The current phase does not evaluate rules, navigate findings or export files.

## M01 automated fixture checks

Run `powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\04-bim-smart-qa\tests\run_ironpython_checks.ps1` from the repository root. Requires the existing pyRevit IronPython 2 engine; no packages are installed. Compilation and fixtures run on IronPython 2.7.12, with DB/UI test doubles. The M01 suite prints `M01 fixture checks passed. No Revit integration was executed.` before the M02 suite runs. This does not mark the manual DISC tests as PASS.

## M02 manual validation

All defects must be seeded manually by the user in the isolated test copy. Record original values and IDs before changing anything. The auditor only reads. Restore values afterwards or discard the test copy. Never alter the original Autodesk sample or a real client model for these tests.

1. **Baseline / RULE-05, RULE-10.** Reload pyRevit (existing extension registration is retained), open `smart-qa-test`, run Smart QA, select Doors and Windows and confirm the scope with Yes. Expected if the model is unchanged: 16 Doors + 17 Windows = 33 scoped/extracted instances, 231 planned evaluations (33 x 7), zero pending evaluations when extraction completes. Severity totals depend on the actual model and are not prescribed. Compare positive Width/Height values with type/instance properties for at least one Door and one Window, including source and millimeters. Capture `08-dimension-validation.png` and record IDs. Repeat with Doors only to confirm no Windows are evaluated.
2. **Missing Mark / RULE-01.** Choose one Door, record ID/original Mark, clear its instance Mark manually, rerun Doors. Expected: ID-001 FAIL/ERROR for that instance; ID-002 SKIPPED for its empty Mark. Capture `05-door-missing-mark.png`. Repeat for one Window, capturing `07-window-validation.png`. Restore original values.
3. **Same-category duplicates / RULE-02.** Choose two Doors, record IDs and original Marks, assign both a unique test string such as `QA-DUP-DOOR-01` (accept Revit's duplicate warning only in this test copy). Rerun. Expected: both IDs have ID-002 FAIL/WARNING; two findings. Repeat on two Windows using a different test string. Capture `06-duplicate-marks.png`; log both category cases and restore original values.
4. **Cross-category policy / RULE-03.** Give one Door and one Window the same unique test Mark `QA-CROSS-01`, ensuring no other instance in either category has it. Audit both. Expected: no ID-002 finding for those IDs if all category Marks were readable and extraction complete. Restore original values. For RULE-04, Unicode/trim/case/leading-zero fixtures already passed; verify practical UI values where feasible.
5. **Unavailable/invalid input / RULE-06 to RULE-09.** Do not force invalid geometry or type IDs into Revit. Fixtures cover unavailable dimensions, wrong storage/spec, zero/negative/non-finite numbers, invalid/unresolved types, lookup failures and incomplete Mark indices. Where a controlled family can demonstrate missing dimensions safely, expect DIM-001/003 NOT_EVALUATED/REVIEW and dependent DIM-002/004 SKIPPED. Record manual cases not reproducible as NOT RUN with fixture evidence; do not call them Revit-verified.
6. **Reconcile.** For each run, planned = PASS + FAIL + NOT_EVALUATED + SKIPPED + pending. Findings = FAIL + NOT_EVALUATED; affected instances are distinct IDs and may be fewer than findings. COMPLETED with REVIEW does not imply full evaluation coverage. Check no model parameter changed as a result of the audit itself.

Before M03, supply the baseline and core Mark/dimension evidence for both categories. The agent records observations without inventing test results. M02 does not offer CSV or navigable findings; those are explicitly M03.

## Automated suite after M02

The runner compiles six source files and runs the discovery fixtures and `test_rules.py`. The expanded suite reports 37 M02 checks. Each suite uses a fresh IronPython engine and simulated DB and UI objects.

## Revit check for the added categories

Reload pyRevit and open Smart QA in `smart-qa-test`. Select **Walls**, **Floors**, and **Roofs** where present. Confirm the run and capture the selector and results. Expect three planned checks per selected instance. Compare one wall length and one available floor or roof area to the Revit properties for the same element. Record unavailable measurements as `REVIEW`. A mixed run adds seven checks for each selected door or window.

## M03 manual validation

1. Reload pyRevit and audit **Doors** and **Windows** in `smart-qa-test` with the same seeded duplicates. If those marks remain, expect four `ID-002` warnings for IDs `485679`, `505974`, `457479` and `706288`.
2. Save the findings CSV to a local folder outside the repository. Click an element ID in **Findings** and use the adjacent show icon. Confirm the element and Mark in Revit. Capture `m03-element-navigation.png`.
3. In Excel, use **Data > From Text/CSV**, choose UTF-8 and comma, and import ID and Mark value fields as Text. Compare the `ElementId`, `RuleId` and row count against the report. With the same four findings, expect four data rows plus the header. Capture `m03-findings-csv.png`.
4. Run the audit again and cancel the save dialog. Confirm the report stays available and no new file is created.

## M04 manual validation

1. In `smart-qa-test`, reload pyRevit and run Smart QA twice with the same selection. Compare counts, findings and order. Check that **Processing time** is shown and discovered and extracted counts agree for each complete category. Capture the summary.
2. Run again and cancel the category selector. If a model scan runs long enough, also try cancelling during processing. Expect the command to end without offering CSV. If processing finishes too quickly, record that live mid-run cancellation was not exercised.
3. With a finding present, accept export and then cancel the save dialog. Confirm the navigation report remains available. Optionally retry with an existing CSV open in another application and verify that a save failure allows choosing another path.

The local fixtures cover incomplete extraction, unreadable values, controlled rule errors, stable ordering, and a cancellation received at the end of evaluation. Those fixtures do not establish live Revit behavior.

## M05 manual validation

1. Reload pyRevit and audit Doors and Windows in the same test model. Select **Default**, then repeat with **Identity Only**. With 33 instances, expect 231 and 99 planned evaluations respectively. The four seeded duplicate Mark warnings should appear in both runs if the same marks remain.
2. Choose **Choose Rules**, uncheck `ID-002`, confirm the active rule list and run. Expect 198 planned evaluations for the same 33 instances and no `ID-002` findings. Clear the rules to check empty selection handling.
3. Select Doors and use **Load JSON Profile** with `profiles/door-comments.example.json`. For 16 doors, expect 32 planned evaluations for `ID-003` and `TXT-001`. Compare one blank and one filled instance Comments value in the test copy. For an invalid profile test, copy the example and replace `ID-003` with `UNKNOWN`. Expect a profile error before extraction. The profile can be rerun on another model to check portability.
4. Capture one **Rule Profile** or **Choose Rules** dialog and one **Audit Results** view showing the profile and active rules.
