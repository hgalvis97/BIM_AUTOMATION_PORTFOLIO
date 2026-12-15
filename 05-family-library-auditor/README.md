# Revit Family Library Auditor

A read-only pyRevit command for checking loadable Revit families against a residential BIM content standard. It identifies missing, misconfigured and empty shared parameters before families enter a project. It reads local files, reports findings by family and type, and leaves remediation to the library owner.

## Install

1. Use Windows with Revit 2024 and pyRevit attached to that installation. The tested setup used Revit 2024.3 in English, pyRevit 7.1 and IronPython 2.7.12. Inspection and auditing require a 2024 host.
2. Keep the complete `05-family-library-auditor` directory together. In pyRevit Settings, add its **src** directory to the custom extension search paths. It contains [FamilyAuditTools.extension](src/FamilyAuditTools.extension). The command locates configuration, fixtures and output storage relative to this layout.
3. Reload pyRevit. Open a practice project and find **VDC → Content Tools → Family Library Auditor**. The Windows account must be able to read the library and create `outputs/` under the project directory. No additional Python packages are required.

![Workflow selection in Revit](screenshots/19-m03-audit-workflow-selector.png)

## Run an audit

1. Close any test families you want to inspect. Documents already open in Revit are skipped.
2. Choose **Audit and export (M03-M05)**, select [family_standards.json](config/family_standards.json), then select [the controlled folder](sample-models/02-controlled-test-families). Discovery reads one directory level.
3. Enter `p05-controlled` as the library ID. Reuse the same ID for subsequent scans of the same logical collection. Use a different ID for a different collection. Avoid machine paths or usernames.
4. Read the summary in pyRevit. Open `outputs/<audit_run_id>/manifest.json` and verify row counts before importing the CSV files. **Cancel** takes effect between files. Remaining files receive `CANCELLED` and the partial report retains completed inspections.

For filename discovery only, choose **Discover files (M01)**. For a version, ownership and category check without parameter evaluation or exports, choose **Inspect families (M02)**. All three modes validate the JSON before selecting the folder.

## Interpret results

`COMPLETED` means inspection succeeded. A completed family can still fail the standard. The [mixed example](examples/sample-audit/manifest.json) includes the five controlled families and a deliberately invalid file.

| Family | Inspection | Compliance | Main observation |
|---|---|---|---|
| Door | COMPLETED | PASS | All five types have codes |
| Cabinet | COMPLETED | FAIL | Two blank codes |
| Elbow | COMPLETED | FAIL | Instance scope |
| Timber | COMPLETED | FAIL | Conflicting GUID and one blank code |
| Window | COMPLETED | FAIL | Missing parameter |
| Invalid fixture | ERROR | ERROR | Rejected before opening |

Start with [findings.csv](examples/sample-audit/findings.csv) for rule outcomes, [audit.json](examples/sample-audit/audit.json) for lifecycle details or the [29-type extract](examples/controlled_content_codes.csv) for a compact review. The six primary outcomes matched expectations in Revit. [Validation coverage](docs/VALIDATION.md) lists the outstanding checks.

## Troubleshooting

| Symptom | Action |
|---|---|
| Button missing | Check the Revit attachment, extension search path and ribbon after reload. Avoid loading a second checkout. |
| Preflight fails | Compare the JSON with the [configuration contract](docs/CONFIGURATION.md). Check exact schema, encoding and rule keys. |
| No candidates | Select the directory containing the RFA files directly. Numbered backups, links and subfolders are excluded. |
| Already open or incompatible | Close user-owned fixtures yourself when appropriate. Use confirmed current-format copies. The command does not upgrade files. |
| FILE_OPEN_ERROR | Inspect the phase in audit.json. A version preflight failure can occur before Revit attempts to open a document. |
| Identity, close or hash error | Stop and inspect open documents and source hashes before retrying. Never force-close a user's work. |
| Missing or incomplete export | Verify write permissions and available storage. Ignore incomplete directories and run again with the same library ID. |

## Technical reference

- [Architecture, Revit API boundaries and maintenance](docs/ARCHITECTURE.md)
- [Configuration and rule semantics](docs/CONFIGURATION.md)
- [Export schema and downstream integrations](docs/EXPORT_CONTRACT.md)
- [Tests, fixtures, evidence and limitations](docs/VALIDATION.md)

The command does not edit families, inspect placed instances, recurse through libraries or automate cloud/workshared projects. Review path-bearing screenshots and family content permissions before external distribution.
