# Commit 01 acceptance checklist

All independent saved-file and auditor acceptance checks below are **NOT RUN**. Preparation observations and English UI screenshot evidence are recorded separately in [test-environment.md](../docs/test-environment.md). Record date, commit SHA, actual release/engine, fixture, expected and actual results, and evidence when executing.

| ID | Check | Acceptance |
|---|---|---|
| ENV-01 | Revit About and pyRevit engine | Actual release, build, UI language, attachment and engine recorded |
| ENV-02 | Inspect five working families | Categories, release compatibility, type counts and type names recorded without changing originals |
| BIM-01 | Load shared parameter file | Existing definition recognized with correct name, GUID and Text data type |
| BIM-02 | Complete compliant door working copy | Correct GUID, Text, Type, Identity Data and nonblank values on every actual type independently confirmed |
| BIM-03 | Prepare negative separate fixtures | Missing, blank, wrong GUID and wrong binding cases documented |
| SAFE-01 | Compare original SHA-256 values | All five originals match `examples/family_selection.json` |
| SAFE-02 | Hash controlled door after closing | Hash recorded; previous file lock resolved without forcing closure or overwriting |

The checks establish fixtures for later auditor tests. They do not verify an auditor implementation, which does not exist in this commit.

Use [expected_results.csv](../examples/expected_results.csv) for the agreed family-specific conditions. Confirm all actual saved door types: the latest preparation screenshot shows `34" x 84"`, so the original proposed five 80-inch sizes must not be assumed. Do not create extra elbow types solely to satisfy a multi-type test.
