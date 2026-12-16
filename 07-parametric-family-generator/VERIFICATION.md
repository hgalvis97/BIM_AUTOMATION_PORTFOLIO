# Project 07 verification record

Implementation base `643873d05f8ebdda5aaf963f2458ad3ddaac1549`.
Follow [testing procedures](docs/TESTING.md) for installation and local checks.

## Standalone results

| Check | Observed result |
|---|---|
| CPython 3.12, `python -m unittest discover -s tests -v` | 26 passed with real M00 files and mocked API boundaries |
| Clean archived checkpoints M01 to M05 | 3, 7, 12, 16 and 20 tests passed respectively |
| IronPython 2.7.12 CLI on Linux with .NET 8.0.20, `ipy tests/ironpython_check.py` | All runtime sources compiled. Hash checks, catalog parsing and temporary JSON/CSV writing passed |
| Valid / invalid / mixed | 7 accepted, 3 rejected, 10-row file rejected with 7 otherwise valid rows |
| `python tests/check_api.py /path/to/RevitAPI.xml` | 55 signatures found in [Nice3point.Revit.Api.RevitAPI 2024.3.60](https://www.nuget.org/packages/Nice3point.Revit.Api.RevitAPI/2024.3.60), ref/net48/RevitAPI.xml |
| M00 manifest | 37/37 sizes and SHA-256 match, including 12 screenshots and 3 RFA files |
| Revit 2024.3, Windows, pyRevit 7.1 | **NOT_RUN** for P07-INT-01 through P07-INT-08 |

The XML check reads documentation only. Multiple Revit enums have identical
English labels. CASEWORK_WIDTH, CASEWORK_HEIGHT and CASEWORK_DEPTH exist in
the reference. Their use in this exact RFA requires the runtime identity
round trip. Neither reference signatures nor mocked results certify .NET
overload binding or setter behavior. M00 manual status is USER_REPORTED_VALID.
No Revit execution, geometry approval, production use or publication is claimed.

## Local output contract

Each action creates a new ignored `outputs/p07_*/` directory. Keep all inputs
under the project in their original relative positions. The generator opens
only a verified copy of sample-models/02-seed/cabinet-seed.rfa. Preserve LF
in local CSVs. The M00 manifest is the trusted baseline.

- **manifest.json** records run ID, action, stage, final status, Revit
  version/build, input hashes and post-check, available IDs, rows, transaction,
  warning messages and errors. Successful generation adds verified count
  and SHA-256 for P07_Cabinet.rfa. Placement records its source run, level
  and instance IDs. Geometry stays NOT_RUN pending separate visual review.
- **generated_types.csv** contains run ID, type name, source line, validation,
  requested and actual width/height/depth in mm, batch status and error.
  Actual values are populated only after reopen. A row ACCEPT does not
  override batch failure. The raw JSON keeps original values. Spreadsheet
  formula prefixes are guarded in CSV output. Actions without catalog rows
  produce a header only.
- **P07_Cabinet.rfa** is eligible for review only with VALUES_VERIFIED,
  matching file hash and unchanged inputs. Persistent warnings block the
  operation. Transaction failures and save errors are recorded when disk
  access permits. No report can be guaranteed if storage itself fails.

## Local M03 validation | 2026-12-14

The standalone table above records the Cloud baseline. Local results below
supersede that snapshot for the M03 trials. The M00 case matrix stays frozen.

- Windows, Revit 2024.3 build 24.3.30.11, English UI, pyRevit 7.1, IronPython.
- Source: de34891 with the material ID conversion in this revision.
- Input: `examples/catalog_valid.csv`, SHA-256
  `D7F044E4C980B1339124D76EE45E155D8E5FCF04F319B965BD475541AA32A388`.
- Seed: `sample-models/02-seed/cabinet-seed.rfa`, SHA-256
  `A0EE6FDCF502439E1FE803654337C7C8681C5EB0A0097626C9FAFE61D6F322B5`.

### Report failure and correction

In run `p07_sga1cg`, the CSV recorded ROLLBACK_CHECKED but the JSON
manifest was empty. IronPython raised `TypeError: 1106920L is not JSON serializable`
when encoding a retained material ID. In `p07_generate.retained_values`,
converting ElementId.Value to a Python integer preserves the numeric ID.
The standalone IronPython check reproduced the failure with System.Int64
and serialized 1106920 and 4294967297 after conversion. All nine tests in
`tests/test_generate.py` passed, including the JSON regression test.

### Reproduction and results

Select **Trial on copy** with the valid CSV for each run. Inspect the local
`outputs/<run_id>/manifest.json` and `generated_types.csv` after each action.

| Case and action | Run | Expected and observed | Result |
|---|---|---|---|
| P07-INT-05 · Rollback after first type | p07_j6b4ej | One type read back, ROLLED_BACK, original inventory restored, ROLLBACK_CHECKED | PASS |
| P07-INT-01 · Check all types | p07_f_pm3y | Seven new types, ten originals retained, COMMITTED, post-commit verification, BATCH_CHECKED | PASS for temporary copy |

All 21 in-transaction dimensions matched the CSV within 0.1 mm.
Maximum absolute difference was approximately 1.14e-13 mm.
Both runs produced readable JSON, reported unchanged inputs and logged no
warnings. Both copies were discarded. The trial starts from the full valid
catalog. A separate two-row trial was not recorded.

At the M03 checkpoint, SaveAs, reopened dimensions, visual review and placement remained
pending. The geometry field was NOT_RUN in both manifests.

## Local M01-M05 consolidation | 2026-12-15

The Cloud table above is historical. The current source baseline is fd51c74
plus the uncommitted M05 fixes. Follow README.md and tests/local_results.csv
for current acceptance limits. M06 is IN_PROGRESS.

| Activity | Run | Recorded outcome |
|---|---|---|
| Positive seed inspection | p07_chjavw | SEED_CHECKED with ten original types |
| Valid preview | p07_vuzvqz | CATALOG_CHECKED |
| Invalid and mixed previews | p07_sb561n; p07_ljqzkr | Expected FAILED |
| Mixed Generate RFA | p07_cralnw | Expected rejection at catalog stage, no transaction or RFA |
| Invalid Generate RFA | p07_oxymvd | Expected rejection at catalog stage, no transaction or RFA |
| SaveAs and reopen | p07_k0ckdk | VALUES_VERIFIED, seven types and 21 values checked |
| Load and place | p07_ide5iy | PLACED, COMMITTED, Level 1, IDs 371878/371879/371880 |
| Repeat load | p07_69siuo | Existing-family conflict before transaction |

All listed success runs reported unchanged inputs and no warnings.
The generated RFA SHA-256 was
2651788480DDA708B135042EAC11F45F321059E732B7DB0BF1F6643DC369F9FB.
All 21 reopened dimensions matched the valid CSV within 0.1 mm, with maximum
absolute deviation approximately 1.14e-13 mm.

Runtime identities recorded by Revit were DOOR_WIDTH (-1001301),
GENERIC_HEIGHT (-1001300) and GENERIC_DEPTH (-1010003), with ForgeTypeIds
familyWidthParam, familyHeightParam and genericDepth respectively.
These are the enum strings observed from this family and runtime.

Selected Family Editor screenshots show the 17-type inventory and the
30 x 30 x 18 inch combined case. A project 3D screenshot shows the three
representative cabinets. The screenshots show no obvious deformation.
At that checkpoint, manual instance confirmation and measured plan/elevation evidence were
pending. Automated geometry fields remain NOT_RUN by design.

### M05 corrections and observations

The initial placement report failed to encode instance ElementId.Value.
Converting that field to Python int resolves the same Int64 encoding issue
previously found in retained materials. Regression coverage serializes the
placement log including IDs larger than a 32-bit signed integer.

The generic destination message originally hid the failing condition.
The diagnostic run p07_m3evzy reported ProjectBrowser as ActiveView.
The corrected UI uses UIDocument.ActiveGraphicalView and passes that view
into destination checks and level selection. Run p07_o47mqu correctly
rejected a graphical Elevation. Run p07_ide5iy accepted the graphical
FloorPlan. Other open documents were not the cause.

### M06 checks executed

- CPython standalone suite passed all 29 tests.
- tests/check_api.py found all 55 required signatures in the installed
  C:/Program Files/Autodesk/Revit 2024/RevitAPI.xml.
- The installed pyRevit IPY2712PR engine, hosted outside Revit in Windows
  .NET Framework, executed tests/ironpython_check.py successfully.
  Runtime sources compiled; valid/invalid/mixed counts were 7/3/10;
  JSON/CSV writing and Int64-to-int JSON conversion passed.
- A hosted-check setup attempt initially lacked the standard library
  search path. The bundled library was then loaded before executing the check.
- M00 payloads remained unchanged as verified by the standalone fixture test.

See evidence/README.md for 36 exact snapshots and evidence/hashes.json
for their hashes. No raw run JSON was edited to claim visual approval.
Pending work is listed in docs/FINAL_ACCEPTANCE.md.

## Delivery documentation review

This DOCUMENT-mode pass consolidates README, installation, architecture,
configuration, data/report contracts, testing, troubleshooting, maintenance
and a standalone technical handoff. No tests were executed in this pass.
Previously recorded results remain attributed to the runs above.

The user subsequently confirmed the instance dimensions as correct.
Their status is USER_CONFIRMED. Dimensioned instance screenshots and a full
measured plan/elevation set remain NOT_RECORDED. Full original acceptance
coverage is incomplete, as detailed in docs/FINAL_ACCEPTANCE.md.

The historical README/Cloud handoff status is superseded by README.md.
The original manifest is preserved at evidence/history/M00_manifest.json.
Only refreshed documentation hashes and sizes in the active manifest are
updated. All six runtime RFA/config inputs retain their original hashes.

No file deletion, new commit, publication, branch change or worktree removal
was performed. Cleanup candidates and final structure await approval in
docs/CLEANUP_PROPOSAL.md.

## Approved cleanup applied

The approved inventory of 53 files was removed after hash and path review.
Raw reports and superseded documents were preserved under evidence before
removal. The verified output run remains available. Runtime RFA/config
inputs and milestone history are unchanged. Active links and documentation
metadata were updated. The fixture test count was adjusted without running
tests in DOCUMENT mode. No application logic changed during cleanup.
See docs/CLEANUP_PROPOSAL.md for the executed scope. Commit and publication
remain pending authorization.

The final cleanup review could not recompute the generated RFA hash because
Revit held the file open. The protected run directory was retained and no
cleanup operation wrote to it. Its previous successful hash remains in the
recorded generation manifest. Recheck after closing the family if needed.

## Final publication verification

The final source check passed all 29 standalone tests. The installed
RevitAPI.xml check found all 55 required signatures. The installed pyRevit
IronPython engine passed the hosted compilation, real catalog, report-writing
and Int64 conversion checks again. Source fixes are committed as 919f029.
Original M00-M06 commits remain individually available.

The generated local RFA has changed since the successful reviewed run.
A read-only shared-stream hash check found 835584 bytes and SHA-256
0B3C6660D8A1CD94FDC0D1980E4E29081864BC11233FABD6281F04852F32BBFC.
The original successful run recorded 495616 bytes and SHA-256
2651788480DDA708B135042EAC11F45F321059E732B7DB0BF1F6643DC369F9FB.
A later save is a possible cause, not an established fact.

This ignored local artifact no longer qualifies for placement with its old
manifest. Regenerate from the pristine seed and valid CSV before using it
again. The input RFA/config hashes remain unchanged. Historical run reports
and screenshots remain evidence of the earlier successful validation.
The modified local RFA is not committed or published.
