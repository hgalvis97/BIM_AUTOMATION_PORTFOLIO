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
