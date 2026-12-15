# Project 07 verification record

Implementation base `643873d05f8ebdda5aaf963f2458ad3ddaac1549`.
Follow [MILESTONE_REVIEW.md](MILESTONE_REVIEW.md) for installation and local checks.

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

SaveAs, reopened dimensions, visual geometry review and placement remain
pending. The geometry field was NOT_RUN in both manifests.
