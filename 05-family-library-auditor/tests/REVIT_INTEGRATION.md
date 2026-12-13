> Current implementation update (2026-12-13): M02 identity review and M03–M05 code are implemented; M06 acceptance preparation is available in [the milestone review guide](../docs/MILESTONE_REVIEW.md). Earlier descriptions of unimplemented features below are historical baseline context. New live Revit acceptance remains NOT_RUN; M02 historical acceptance remains PARTIAL.

# Local Revit integration procedure

Status: **NOT_RUN**. This is a procedure for use after implementation, not an executed report. M01 provides a configuration/discovery preview button only; complete its [local acceptance](M01_MANUAL.md) first. M02 now provides a lifecycle reader awaiting [local acceptance](M02_MANUAL.md). Parameter inventory, standards evaluation and exports described below remain unimplemented.

## Before implementation acceptance

1. Use the approved project branch/commit. Record SHA, date, Revit About version/build, English UI, pyRevit attachment and active IronPython engine. Confirm all API usage against Revit 2024.
2. Read [the six expected cases](expected_results.csv), [manifest](fixture_manifest.csv) and [manual checklist](manual_test_plan.md). Verify actual bytes against the manifest before opening. Do not silently refresh a mismatched baseline.
3. Independently inspect the saved controlled families. Record actual categories, types/counts, shared GUID, Text data type, scope, family UI group and relevant values. Use supported API metadata for GUID confirmation; screenshots of names alone are insufficient. The door must have a nonblank code on every type. The cabinet must have at least one empty type value. The window must lack the parameter, elbow use Instance scope, and Timber use the documented conflict GUID.
4. Load both shared definition files manually and confirm compatibility. Record the prior shared-parameter file selection and restore it, or the canonical definition when appropriate, after inspection. Do not regenerate either GUID.
5. Use independent disposable copies for any exploratory edit or upgrade. Do not save the tracked original/controlled fixtures or alter formulas, lookup tables, types or geometry merely to make a test pass. Record unexpected real conditions and resolve them explicitly.
6. Record before-test file hashes and the set of documents already open in Revit. Close fixture documents yourself when finished preparing; the tool must not close user documents.

## Install and execute only after M01–M05 exist

Installation instructions must be finalized against the actual implemented extension. Use pyRevit's supported extension configuration to attach this project's `src/FamilyAuditTools.extension`; record the actual setup. Reload only when appropriate, then locate the implemented VDC / Content Tools entrypoint. Do not install Revit or assume a newer engine is compatible.

1. Run discovery on `sample-models/02-controlled-test-families/`: expect five selected families and no numbered backups. Handle extension case without including .0001.rfa-style backups.
2. Select `config/family_standards.json`. Confirm all seven checks are recognized and malformed/unsupported JSON blocks an audit before opening anything.
3. Audit the five controlled families. Compare findings and actual targets with expected_results.csv. Extra violations are observations to investigate; do not suppress them or claim the fixture was verified merely because the expected code appears.
4. Audit `sample-models/03-edge-cases/` separately: the MVP is nonrecursive, so the invalid file is not implicitly included in the controlled folder run. Expect FILE_OPEN_ERROR / ERROR for the independent text fixture. No parameter findings should be invented for it.
5. To test mixed-batch isolation, use an ignored disposable folder under outputs with copies of selected files, including invalid-family.rfa. Preserve tracked files. Confirm an invalid file does not prevent other files from receiving terminal results.
6. Exercise empty folder, folder-picker cancellation and cancellation between files. Record whether files not processed have explicit terminal statuses. Do not attempt cancellation inside an unsafe Revit API operation.
7. Open a fixture as the user, then invoke its scan: expect an explicit already-open skip, no tool ownership and no closure of the user's document. Record exact implemented status mapping.
8. Verify unsupported release/upgrade preflight using a separate authorized disposable fixture. No incompatible-release fixture is supplied in M00; leave this case NOT_RUN until one is available and the safety method is confirmed. Do not create one by upgrading tracked source files.
9. Export to ignored outputs. Check encoding, commas/quotes, UTC timestamps, schema/standard versions, record relationships, finding targets, and totals. Test accents/commas using synthetic DTO/report data if the actual family names do not contain them.

## Read-only acceptance

After each run, confirm no additional tool-owned document remains open, user-owned documents remain intact, and tracked fixture hashes still match the before-test values. No Transactions or saves should occur. A transaction rollback is not evidence of restoring a saved file.

Keep originals separate from controlled inputs: original files are BASELINE_ONLY, not expected compliant families. The invalid file is intentionally not a Revit document. Never claim all eleven files are valid Revit families.

## Recording results

For each P05-T01–T08 scenario, record commit SHA, configuration version, actual environment, input file/hash, steps, expected result, actual result, PASS/FAIL/NOT_RUN, evidence path and open issues. Actual results must come from execution, not inference from M00 screenshots or synthetic pure tests. Capture Timber GUID evidence and actual per-type door/cabinet values.

Keep prepared expectations unchanged while recording actual outcomes. Explain any accepted fixture/configuration changes, retain original hashes and update manifests only through a reviewed change. Summarize implemented, static-checked, pure-tested and Revit-tested scope separately in the validation log. No public release is authorized by executing this procedure.
