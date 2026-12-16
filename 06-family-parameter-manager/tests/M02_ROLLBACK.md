# M02 Local Rollback Harness

Status: STATIC_CHECKED with IronPython 2.7.12.0; local REVIT_TESTED PASS for post-ADD rollback. See [validation](../docs/VALIDATION.md) and [rollback evidence](../docs/evidence/m02-rollback-check.json). This is a test-only pyRevit button,
separate from Batch Family Parameter Manager. No production p06 module is changed.
The harness is retained under tests/local-harness, outside the active extension.

## Purpose

Use the actual p06.writer.modify, selected and transact functions and actual
Revit.add. The test adapter adds the canonical definition, verifies it exists
in memory and immediately raises a dedicated InjectedFailure. Production
transact must call RollBack; production selected must restore the initial
Application.SharedParametersFilename. Test overrides forbid Set and SaveAs.

The harness copies the immutable controlled Window to a new UUID directory under
outputs/m02-rollback/. It never opens a preserved fixture for writing.
It compares the pre-transaction snapshot with the post-rollback snapshot before
closing the owned document without saving. It verifies the working copy and
all 13 fixture hashes and checks the exact global selection against its initial
in-memory value. Absolute Shared Parameter paths are not written to the report.

## Local steps

1. For an authorized rerun only, copy tests/local-harness/M02 Rollback Check.pushbutton into src/FamilyParameterTools.extension/VDC.tab/Content Tools.panel/. Keep a practice project open and fixtures closed; reload pyRevit.
2. Locate VDC / Content Tools / M02 Rollback TEST ONLY.
3. Click it and read the test-only confirmation. Choose Yes to run this one check.
4. Expect PASS with transaction and transaction_status_after both RolledBack,
   parameter_added_before_failure=true, expected_failure_observed=true,
   parameter_absent_after_rollback=true, snapshot_restored=true,
   close=CLOSED_WITHOUT_SAVE, shared_selection_restored=true,
   save_calls=0, assign_calls=0, working_preserved=true and fixture_preservation=MATCH.
5. Share the result; retain outputs/m02-rollback/<UUID>/rollback-check.json.
   The disposable input RFA in that folder is not a saved modified output.
6. After review, move the temporary test button back out of src and reload pyRevit. On FAIL/Stopped, inspect the report and Revit before retrying. Do not close or
   save arbitrary documents to bypass an ownership or transaction error.

No physical fixture corruption, special parameter values or production failure
switch is needed. Revit success is recorded only after actual local execution.
A PASS verifies this specific post-ADD failure path; it does not cover every
possible commit, save, close or rollback failure.

## Dormant harness location

The active ribbon button was removed after the observed passing run. Its source
is preserved at tests/local-harness/M02 Rollback Check.pushbutton/script.py.
Project-root discovery and the production lib path are resolved from filesystem
markers, so an authorized temporary copy back into the panel is reproducible.
The relocation is syntax-checked only; the recorded live PASS belongs to the
original button placement. No new failure injection or Revit rerun was performed.
