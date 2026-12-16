# Testing and reproducibility

## Validation levels

Standalone tests use real CSV/fixture files with mocked Revit boundaries.
IronPython smoke checks compile runtime source, parse catalogs and write
reports outside Revit. XML checks inspect reference signatures.
Local Revit runs establish API binding and observed model behavior.
Use tests/local_results.csv for current outcomes. The original
tests/expected_results.csv is the M00 expected-results snapshot.

## Standalone checks

Run from the Project 07 directory with an available CPython interpreter.

```powershell
python -B -m unittest discover -s tests -v
python -B tests/check_api.py "C:\Program Files\Autodesk\Revit 2024\RevitAPI.xml"
```

With an independently available IronPython CLI, run
ipy tests/ironpython_check.py. The recorded local check used the installed
pyRevit IronPython engine in an external .NET Framework host with its bundled
standard library. It did not run Revit.

The existing test_seed fixture test expects all 32 active manifest payloads
to match bytes and hashes. Preserve that contract or review changes to it
explicitly. No checks in this document were executed in DOCUMENT mode.

## Local Revit reproduction

Use Revit 2024.3 build 24.3.30.11, English UI, pyRevit 7.1 and IronPython.
Keep input fixtures closed. Register one extension copy. Reload after
source changes. Record commit plus working-tree changes when the tested
source is not fully committed.

| Case | Procedure | Expected |
|---|---|---|
| INT-01 | Trial on copy / Check all types, then Generate RFA with valid CSV | Seven new types, ten originals retained |
| INT-02 | Generate RFA with invalid CSV | Whole-file rejection before writes |
| INT-03 | Generate RFA with mixed CSV | Reject all ten rows as a batch before writes |
| INT-04 | Inspect seed, then separate incompatible-parameter harness | Positive identity check and explicit negative rejection |
| INT-05 | Trial on copy / Rollback after first type | ROLLED_BACK and restored inventory |
| INT-06 | Generate, reopen and inspect output | 21 values within 0.1 mm and coherent reviewed geometry |
| INT-07 | Load and place in an unsaved floor-plan project, then repeat | Three instances and second-load rejection |
| INT-08 | Compare hashes before/after operations | Originals and seed unchanged |

For INT-04 do not modify the trusted seed or weaken its hash guard. Use a
disposable scratch family/harness to exercise parameter guards. This
negative test remains NOT_RUN in Revit. Mocked guard tests passed.

Also exercise valid generation cancellation and a controlled save failure
on disposable content if complete coverage is required. These remain
NOT_RUN locally. Failure injection must not be added to production behavior.

## Evidence and interpretation

Record environment/build, commit, source changes, run ID, catalog/seed
hashes, requested/readback values, transaction outcome, warnings and
screenshots. Preserve generated files together with reports. CSV row
ACCEPT is not a successful whole-batch result.

The generated family report can show geometry=NOT_RUN after successful
numerical verification. Human geometry review is documented separately.
The user confirmed instance dimensions in conversation. Dimensioned
project screenshots and a full measured plan/elevation set are absent.
Do not manufacture those artifacts.

No benchmark or demo has been recorded. No performance saving is claimed.
