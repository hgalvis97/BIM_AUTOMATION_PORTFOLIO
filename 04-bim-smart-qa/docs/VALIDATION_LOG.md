# Project 04 validation log

## M00 — Initial evidence, 2026-11-29

Tested revision: `main` at `8fb8806`, with an existing root README modification and new uncommitted Project 04 files. Inspector: Codex. Evidence: local commands and source/configuration inspection; no Revit execution.

| Test | Expected | Observed | Status |
|---|---|---|---|
| PRE-01 | Record branch and preserve unrelated changes | `main`, `8fb8806`; existing root README modification preserved | PASS (STATIC REVIEW) |
| PRE-02 | Confirm actual Revit, pyRevit and active runtime | Installed Revit `24.3.30.11`, clone `7.1.0.26319+1907`; active engine/version not confirmed because registry attachment query failed | BLOCKED for active runtime verification |
| PRE-03 | Identify separate ignored test copy | Copy created at `sample-models/smart-qa-test.rvt`; `*.rvt` ignore rule applies; no tracked model | PASS for filesystem/ignore check; Revit opening NOT RUN |
| PRE-04 | Verify registration strategy and preserve earlier tools | Existing three roots observed unchanged; proposed independent Project 04 root documented | NOT RUN for actual loading/imports and existing button regression |

Master guide copy: SHA-256 equality checked against supplied file. No guide content edited. No Project 04 automated rule tests or button executions have occurred.

## M00 — User screenshot evidence, 2026-11-29

- Evidence type: REVIT MANUAL (user-provided screenshot in this chat).
- Observed: pyRevit settings show `IronPython 2 (2712): Custom pyRevit IronPython 2 Engine` as the active engine. A separate CPython engine is also listed; it does not change the selected IronPython engine.
- Observed: Project Browser is labeled `smart-qa-test`, and the Autodesk sample title sheet is visible behind settings. This confirms a project with the expected test-copy name is open; its full file path is not visible.
- PRE-02 update: active IronPython engine selection confirmed. Exact runtime patch version and active Revit/pyRevit About versions are not displayed in this screenshot; installed binary/clone versions remain the local evidence above. Initial CLI registry-query restriction remains historical, not a blocker to observing the engine selection.
- PRE-03 update: test-model opening evidenced by visible project name and sheet. Category counts and actual Project 04 behavior remain NOT RUN.
- PRE-04: previous project buttons are not visible in this screenshot; load confirmation remains pending.
- Screenshot retained as chat evidence only; original includes account information and has not been copied into publishable project screenshots.

## M00 — Sign-off

- Deliverables: project folders, source guide copy, historical context snapshot, preflight and documentation skeleton.
- Outstanding: exact runtime patch/active About versions if needed, existing button load confirmation, branch agreement and phase approval. Engine selection and opening a project named `smart-qa-test` are now evidenced above.
- User approval: PENDING.
- Commit / push / merge: NOT PERFORMED.
- Next milestone: M01 — NOT STARTED.

## M00 — User sign-off update, 2026-11-29

- User confirmed previous buttons are present and explicitly requested branch creation and M01 start.
- Decision: APPROVED to proceed using the installed Revit/pyRevit evidence and screenshot-confirmed IronPython 2 (2712) selection. Earlier pending observations remain above as historical evidence.
- Created branch: `feature/smart-qa-auditor`, from `main` at `8fb8806`. Existing root README change preserved. No commit, push or merge.
- Subsequent local engine fixture execution reports IronPython `2.7.12 (2.7.12.1000)`, assembly `2.7.12.0`, .NET Framework 4.8. This is the installed engine, not an independent live Revit runtime query.

## M01 — Implementation and local checks, 2026-11-29

- Revision: uncommitted Project 04 working tree on `feature/smart-qa-auditor`.
- Evidence types: STATIC REVIEW and UNIT TEST; no Project 04 Revit button execution.
- Command: `powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\04-bim-smart-qa\tests\run_ironpython_checks.ps1`.
- Result: PASS. Three source files compiled with installed IronPython 2.7.12; all behavioral fixture checks passed. Final output: `M01 fixture checks passed. No Revit integration was executed.`
- Coverage: missing/invalid/family/linked document guards; 64-bit ID preservation; localized category identities; instance counts; unsupported categories; exclusions; count reconciliation; collector disposal; empty model; read/iteration failures; cancellation; bounded diagnostic samples; supported-only UI options; one/two/empty selection; escaped model HTML; incomplete-discovery selection guard.
- Initial runner invocation without process-only execution-policy option was blocked by Windows PowerShell AuthorizationManager. Successful invocation above changes no persistent execution policy.
- Local source inspection: installed pyRevit `forms/_ipy.py` exposes `ProgressBar(cancellable=True, indeterminate=True)` and `SelectFromList.show(multiselect=True, name_attr=...)`; output exposes `print_html`. Real WPF interaction remains pending.
- Safety: no source model-write operations; modules retain no document/element state between commands. No model save or installed setting change performed.

| Test | Status | Pending evidence |
|---|---|---|
| DISC-01 | NOT RUN in Revit | Extension loads, icon/button visible, actual package import and previous buttons preserved |
| DISC-02 | NOT RUN in Revit | Compare measured Doors/Windows counts with equivalent independent scope |
| DISC-03 | PASS with fixtures; NOT RUN in Revit | Single and multiple choices match real inventory |
| DISC-04 | PASS with fixtures; NOT RUN in Revit | Unsupported categories visible only in inventory; real model exclusions checked |
| DISC-05 | PASS with fixtures; NOT RUN in Revit | Cancel/empty selection exits without audit/CSV |
| DISC-06 | PASS with fixtures; NOT RUN in Revit | Empty/unsupported project, family document or disabled-button behavior |

## M01 — Initial sign-off status (historical)

- Implemented: extension/button/icon, discovery module, category selection, fixtures and manual test instructions.
- Mandatory outstanding: real Revit DISC-01 through DISC-06 evidence or explicit justified waiver where applicable.
- Screenshot references: pending; see TEST_PLAN.md for expected filenames. No fabricated screenshots.
- User decision: PENDING.
- Commit / push / merge: NOT PERFORMED.
- Next milestone: M02 — NOT STARTED until explicit approval.

## M01 — User evidence and progression, 2026-11-29

- User provided two real screenshots and requested the next phase. A subsequent message explicitly requested clarified scope, documentation and a Git commit.
- Evidence: Revit title bar shows Autodesk Revit 2024.3 and `smart-qa-test`. Existing Project 01/02/03 buttons and the coffee-cup Smart QA button appear. The selector offers Doors (16) and Windows (17); both are checked.
- Output screenshot: 5,126 collector instances processed, 4,149 excluded, zero discovery errors. Selected category IDs: Doors `-2000023`, Windows `-2000014`; 16 + 17 = 33 selected instances. These are measured tool outputs, not an independent count comparison.
- DISC-01: PASS for observed extension loading, actual module import, visible button/icon and preserved prior buttons. Prior tools' execution was not retested.
- DISC-02: measured counts recorded; independent scope-equivalent comparison remains NOT RUN.
- DISC-03: PASS for actual multiple-category selection/confirmation; single-category manual repetition remains NOT RUN (fixture passed).
- DISC-04: unsupported categories visibly appear in inventory while the selector offers only Doors/Windows. Detailed real-model exclusion reconciliation remains pending.
- DISC-05/06: cancellation/empty/family-project manual evidence remains NOT RUN (fixtures passed).
- Screenshot saved: [Multi-category selection](../screenshots/03-multi-category-selection.png), unchanged from user attachment. Output screenshot remains chat evidence because the window header includes a machine/account label.
- User direction: proceed to M02. Remaining manual evidence is retained as pending; no untested case is relabeled PASS or silently waived. This progression follows the current user's explicit instruction.

## M02 — Implementation, scope and automated checks, 2026-11-29

- Scope decision: inventory eligible model categories across the host; audit rules only for Doors/Windows in the initial MVP. Other category rule packs require their own specification and tests after the MVP. M05 configuration alone does not expand category support.
- Implemented: `element_extractor.py`, `qa_rules.py`, `rule_engine.py`, button integration with scope confirmation, run ID/UTC, basic values/findings output and coverage counters.
- Default rules: ID-001/002/003 and DIM-001/002/003/004. Mark uniqueness is category-wide, Unicode trim/upper; never compare Doors against Windows.
- Evidence type: UNIT TEST and STATIC REVIEW on the uncommitted Project 04 tree, branch `feature/smart-qa-auditor`.
- Command: `powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\04-bim-smart-qa\tests\run_ironpython_checks.ps1`.
- Result: six production source files compiled on installed IronPython 2.7.12; M01 regression suite and 34 M02 behavioral checks passed. DB/UI doubles were used; no live M02 execution occurred.
- Actual captured command output: [M02_CHECK_RESULTS.txt](M02_CHECK_RESULTS.txt).
- Technical reference check: built-in Mark/DOOR_WIDTH/DOOR_HEIGHT/WINDOW_WIDTH/WINDOW_HEIGHT and family/type name parameters, Definition.GetDataType, SpecTypeId.Length, ElementId(BuiltInCategory) and FilteredElementCollector.OfCategory checked in installed Revit 2024 API XML.
- RULE-01 to RULE-10: fixture-covered where applicable; actual seeded Mark/dimension cases in Revit remain NOT RUN. Follow TEST_PLAN.md before approving M03.
- Revision identity: source is included in the authorized local Project 04 commit; obtain its exact hash with `git log -1 --format=%H -- 04-bim-smart-qa`. No push or merge is authorized by the local commit request.

## M02 — Sign-off

- Implemented and locally tested: initial Doors/Windows extraction and seven-rule engine; basic result output.
- Revit verification: NOT RUN for M02, pending user execution and real screenshots.
- Mandatory outstanding: core Mark and positive-dimension checks on Doors and Windows; any remaining gaps explicitly recorded.
- User approval of M03: PENDING; M03 NOT STARTED.
- Local implementation/documentation commit: explicitly authorized by user, distinct from approval of M02 runtime behavior. No publication or merge.

## M02 — Category expansion, 2026-11-29

The user requested more selectable model categories before further work. Walls now have type and length checks. Floors and Roofs have type and computed area checks. The original seven Door and Window checks remain in use. Rule set version is `1.1`.

IronPython 2.7.12 compiled all six production modules. The discovery suite and 37 rule and integration-fixture checks passed, including mixed category selection, zero area, and unavailable area.

The user ran Smart QA in `smart-qa-test` on Revit 2024.3. The output shows door dimensions and two roof instances with positive computed areas, approximately 173.14 m² and 70.79 m². The findings table shows no findings for the evaluated rules. The screenshot does not show coverage counters or wall and floor rows, so those checks remain pending. The original screenshot is kept in the ignored `screenshots/local/` folder because the output header contains an account label.

## M02 — Duplicate Marks in Revit, 2026-11-29

RULE-02 observed in `smart-qa-test` on Revit 2024.3. Smart QA reported `ID-002`, `FAIL/WARNING`, on both instances in each pair. Doors `485679` and `505974` shared Mark `207`. Windows `457479` and `706288` shared Mark `93`. The screenshot also shows positive dimensions for several windows. Coverage totals and missing Mark were outside this screenshot. Original evidence is in the ignored `screenshots/local/m02-duplicate-marks.png` because the output header includes an account label.

## M03 — Report and CSV implementation, 2026-11-29

The audit report includes native pyRevit element links and prompts for CSV export. The IronPython suite passed the navigation formatting fixture and real temporary-file checks for UTF-8 BOM, headers, Unicode, quoting, embedded newlines, 64-bit IDs, formula-like text, overwrite protection and header-only export. Live navigation, save dialog and Excel import remain pending. The user will commit after testing in Revit.

### Revit and CSV evidence

The user demonstrated the show link for window `457479` in `smart-qa-test` on Revit 2024.3. The screenshot shows the highlighted window and all four `ID-002` warnings. The exported CSV was read back with PowerShell and contains four `COMPLETED` findings with matching IDs, Marks, and related IDs. The UTF-8 BOM was verified. Excel import and save cancellation remain unverified. The original screenshot is in the ignored `screenshots/local/` folder because the report header includes an account label. The generated CSV is archived locally as `evidence/exports/m03-audit-findings-doors-windows.csv`.

## M04 — Audit resilience implementation

Discovery and detailed extraction share element eligibility. The results show per-category reconciliation and elapsed time by phase. The engine reads findings and related IDs in deterministic order and checks for cancellation at completion before offering export. The local IronPython suite passed, including new checks for scope parity, collector ordering, late cancellation and the processing-time output. Timings and cancellation in Revit await user verification.

### M04 Revit evidence, 2026-11-29 local time

The screenshot shows a `COMPLETED` audit on Revit 2024.3 with 16 doors and 17 windows selected, 33 instances extracted, zero unprocessed instances and four findings. Discovery took 0.29 s, extraction 0.33 s and rule evaluation 3.62 s. The M03 and M04 CSV exports contain the same four findings in the same order. Every field matches apart from `AuditId` and `AuditTimestampUtc`. The screenshot and M04 CSV share audit ID `da5478dc-9e4c-4c28-9c59-4748b5eb30df`.

The CSV is archived locally as `evidence/exports/m04-repeat-findings-doors-windows.csv`. The original screenshot is at `screenshots/local/m04-audit-results.png`. Both folders are excluded from Git. Live cancellation during processing and cancellation in the save dialog remain unverified.

## M05 — Audit profiles

Added Default, Identity Only, interactive rule selection and local JSON profile loading. The optional `TXT-001` policy checks the Revit built-in instance Comments field for selected categories. Local IronPython fixtures passed checks for evaluation counts, disabled duplicates, rule prerequisites, schema validation and Comments read states. Live pyRevit dialogs and JSON file loading await Revit validation. The existing CSV schema continues to store the active profile name.

### M05 Revit evidence, 2026-11-29 local time

Revit 2024.3 showed all four profile choices. The Default run completed for 16 doors and 8 floors in `smart-qa-test`. The report shows profile version `1`, rule set `1.1` and the categories for each displayed rule. CSV audit ID `ea09ffdf-0c2b-49ed-a665-acc60ac15e78` matches the report. The CSV contains two `ID-002` warnings for door IDs `485679` and `505974`, both with Mark `207`. CSV scope and results are evidence for the Default run. Identity Only, Choose Rules and JSON loading remain pending in Revit.

- [Profile picker](../screenshots/m05-profile-picker.png)
- [Model category inventory](../screenshots/m05-model-category-inventory.png)
- [Default scope confirmation](../screenshots/m05-default-audit-confirmation.png)
- [Default audit results](../screenshots/m05-default-audit-results.png)
- [Default findings CSV](../evidence/exports/m05-default-findings-doors-floors.csv)

Project evidence is now included in Git at the user's request. Earlier exclusions described in this log were superseded. The prior M02 through M04 screenshots and the M03 and M04 CSV exports are eligible for tracking alongside this evidence. Original screenshots are preserved, including the account label shown by pyRevit in some images.

## M06 — Portfolio handoff and verification

| Check | Evidence and status |
|---|---|
| REL-01 | Revit 2024.3 and pyRevit 7.1 sample-model workflow demonstrated through M05. Fresh registration on a separate installation and live alternate profiles remain pending. |
| REL-02 | Existing buttons are visible in the supplied Revit screenshots. Their full workflows were outside this project’s validation. |
| REL-03 | README, agent guide and handoff describe current implementation. The IronPython suite passed and 43 relative documentation links resolved locally. |
| REL-04 | Scope reviewed against code/evidence baseline `da0f285`. The sample RVT remains ignored. Selected sample exports and original screenshots are tracked with the maintainer's approval. |
| REL-05 | The maintainer requested the documentation closeout and approved keeping the account label visible. The M06 commit and public release are handled separately by the maintainer. |

See the [technical handoff](HANDOFF.md) for module responsibilities and release history. Earlier phase notes reflect knowledge at the time of each check. M06 adds documentation and does not establish new live Revit or Excel behavior.

## Template for subsequent evidence

- Date / tester:
- Milestone / test ID:
- Evidence type: REVIT MANUAL | UNIT TEST | STATIC REVIEW
- Versions / model label / tested revision:
- Preconditions / affected element IDs:
- Steps:
- Expected result:
- Actual result:
- Status: NOT RUN | BLOCKED | FAIL | PASS
- Real screenshot or command evidence:
- Limitations / defect / explicit user waiver:

Never convert pending or blocked cases into PASS based on historical Project 01 results.
