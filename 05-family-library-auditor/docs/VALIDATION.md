# Validation record and reproduction guide

**Scope as of 2026-12-14.** All six primary fixture outcomes matched the standard or the expected file error. The controlled audit, mixed batch, cancellation and empty export passed their observed checks. Full independent acceptance remains partial. No performance savings or cross-version compatibility are claimed.

## Environment and integrity

Windows, Revit 2024.3 English, pyRevit banner `7.1.0.26319+1907:2712:2024.3.30`, IronPython 2.7.12. The separate Revit About build was not captured. Local runs used base `f8eee9bc144877e9d10c0496b260513c92714243` plus the document identity correction after the first failed audit. The later workflow message and descriptive configuration status changes have not been rerun in Revit. Policy `residential-bim-content` 1.0 and schema 1.0.0 were unchanged.

The [fixture manifest](../tests/fixture_manifest.csv) records eleven byte sizes and SHA-256 digests. Its category verification field records preparation history. Five original families are comparison baselines. Five copies carry the controlled test conditions. The sixth test input is a 166-byte text file with an RFA extension. The two door files share a name, so verify the parent directory. Never save, upgrade or overwrite the fixtures. Keep the Git binary attributes, including for the invalid fixture.

## Reproduce automated checks

From the project root, close fixtures in Revit and run these commands in Windows PowerShell. Use CPython 3.12 for the standalone suite. The syntax checker loads the installed pyRevit assemblies. Supply `-EngineDirectory` if the IPY2712PR engine is elsewhere.

```powershell
python -B -m unittest discover -s tests -p "test_m*.py" -q
.\tests\check_ironpython_syntax.ps1
```

| Check | Local result |
|---|---|
| Configuration and discovery | 17 passed, including all eleven fixture size and hash comparisons |
| Document lifecycle with controlled adapters | 30 passed, including a closed reference, equal-count replacement, extra document and snapshot failure |
| Inventory, evaluation, batch and export | 14 passed, including Unicode filenames and CSV quoting in values |
| Installed IronPython | 11 runtime sources compiled, syntax only |

The 61 standalone tests do not open Revit. CPython may warn about `datetime.utcnow()` in the IronPython-compatible timestamp helper. A file lock can prevent hashing. Close that fixture and repeat the check without changing the baseline.

## Reproduce in Revit

Follow the [installation guide](../README.md). Use a practice project, record the active documents, select the supplied configuration and keep the test files closed except during the ownership check. Record run ID, code revision, environment, input hashes and unexpected findings. Use a local disposable folder for temporary copies. Compare the actual exports with the [fixture matrix](../tests/expected_results.csv) and [sample](../examples/sample-audit/manifest.json). Matrix evidence paths start at the project root, and parameter value links are relative to the matrix.

| Case | Steps and expected result | Observed evidence |
|---|---|---|
| P05-T01 | Discover the controlled, edge and empty folders. Cancel each picker separately. Try a disposable JSON copy with schema 2.0.0. Audit an empty folder using `p05-empty`. | [Discovery](../screenshots/10-m01-controlled-family-discovery.png) found 5 candidates and excluded 6 local backups. Fresh checkouts may have none. Edge discovery found 1 candidate. [Schema rejection](../screenshots/13-m01-unsupported-schema-rejected.png) and [empty audit](../screenshots/27-m05-empty-folder-audit.png) worked. Both picker cancellations were operator-reported. |
| P05-T02 | Audit `sample-models/02-controlled-test-families` as `p05-controlled`. Compare the door in Family Types with the five exported types. | PASS in the audit. [Door](../screenshots/31-controlled-door-family-types.png) confirms all five names and DOOR-INT-2480 on the 24 by 80 inch type. The other four values have API evidence only. |
| P05-T03 | Distinguish a missing definition from a present parameter with empty text. | [Window](../screenshots/07-window-missing-parameter.png) missing. Cabinet blank on [36 inches](../screenshots/08-cabinet-empty-parameter.png) and [1000mm](../screenshots/23-cabinet-1000mm-empty-value.png). [Audit](../screenshots/21-controlled-audit-completed-cabinet.png) reported both. |
| P05-T04 | Compare canonical and conflict GUIDs with exported metadata and inspect binding in Parameter Properties. | [Elbow](../screenshots/09-elbow-incorrect-parameter-binding.png) used Instance. [Timber](../screenshots/22-controlled-audit-elbow-timber-window.png) matched the conflict GUID and also had an [empty 6x12 value](../screenshots/24-timber-6x12-empty-value.png). [GUID comparison](evidence/30-shared-parameter-guid.csv) covers controlled and mixed runs. |
| P05-T05 | Verify missing prerequisites suppress dependent checks. Exercise ambiguous or unreadable metadata with controlled adapters. | Window and elbow show NOT_APPLICABLE. A live unsupported-metadata REVIEW case remains unexecuted. |
| P05-T06 | Inspect the controlled folder with the cabinet open, then audit `sample-models/03-edge-cases` as `p05-edge-cases`. | [Cabinet skipped](../screenshots/17-m02-already-open-family-skipped.png) before the identity fix. [Invalid file](../screenshots/25-invalid-family-audit-export.png) produced FILE_OPEN_ERROR during version preflight, NOT_OPENED and no invented parameters. Incompatible-release input remains untested. |
| P05-T07 | Copy the five controlled files and invalid file into a single empty directory. Audit twice with `p05-mixed`. On the second run press Cancel during processing. | [Mixed batch](../screenshots/26-m05-mixed-batch-fault-isolation.png) completed Timber and Window after the fourth input failed. [Cancellation](../screenshots/28-m05-user-cancellation.png) completed three and cancelled three. Timing can vary. All six file IDs remained stable across distinct run IDs. |
| P05-T08 | Recheck hashes. Reconcile UTF-8 CSV fields, references and counts against audit.json and manifest.json. | [Six runs](evidence/29-export-reconciliation.csv) covered 30 tables and 2,982 data rows. MATCH indicates export consistency even for a failed run. The empty run contained headers only. |

## Regression and acceptance boundaries

- The initial controlled audit `04961c65-7df0-49b8-9a85-8d3b21991eac` stopped with DOCUMENT_SET_UNVERIFIED and four cancellations. The cabinet closed without saving and its hashes matched. An adapter reproduced a failure when comparing a closed reference. The original Revit exception type was unavailable.
- After the [identity fix](ARCHITECTURE.md), controlled run `5cd70288-eee5-4192-9f91-f7b583047124` reported five COMPLETED, PRESERVED, CLOSED_WITHOUT_SAVE records with matching hashes. Earlier manual counts of two documents before and after were diagnostic only. Empty owner names used Document.Title with REVIEW.
- Mixed run `2ddd2766-07c6-43e6-b49e-39ed5c636a73` produced 6 file records, 29 types, 153 parameters, 826 values and 55 findings. Its [type extract](../examples/controlled_content_codes.csv) includes all observed codes. The cancelled run retained 16 types, 90 parameters, 429 values and 34 findings. Remaining files had no inventory or findings.
- Still open for independent acceptance are a complete manual inventory comparison, manual loading of both definition files with restoration of the prior selection, and live unsupported-version, unsupported-metadata and induced read or close failures. Use only disposable inputs and a safe harness for failure cases. Never modify tracked fixtures to create a failure. No clean-machine installation or downstream consumer run has been certified.
