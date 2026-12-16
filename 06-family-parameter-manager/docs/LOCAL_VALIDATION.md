# Local Validation Record

## M01 - agreed local preview scope closed, 2026-12-14

Implementation: 13cc3a3, integrated with origin/main in fef1f65.
Local additions: icon and approved Window CSV; runtime source is unchanged.
Environment observed in supplied output: Revit 2024.3, English UI;
pyRevit 7.1.0.26319+1907:2712:2024.3.30. No separate About build capture.
Evidence is user-supplied screenshots and pasted Revit output, supplemented by
independent filesystem hashes. No new standalone tests were run for this record;
Cloud's 19 passing tests remain a reported result, not a local rerun.

| Record | Input and actual result | Evidence |
|---|---|---|
| M01-01 | Header-only CSV rejected: No requested values in CSV | screenshots/06-m01-01-empty-csv.png |
| M01-02 | Window: INSPECTED / READY; one ADD / MISSING plus six SET; exact approved codes and six actual types | screenshots/06-m01-02-window-preview.png plus user-supplied full output |
| M01-03 | Omit Window 36" x 60": CONFLICT / INCOMPLETE_COVERAGE; visible assignments SKIP / FAMILY_BLOCKED; user confirmed expected behavior | screenshots/06-m01-03-incomplete-coverage.png |
| M01-04 | Door equal value NO_CHANGE; different text SKIP / PRESERVE_EXISTING; Elbow CONFLICT / BINDING; Timber CONFLICT / GUID, both with FAMILY_BLOCKED | screenshots/06-m01-04-combined-preview.png plus full pasted output summarized in docs/evidence/m01-final-observations.csv |

The final screenshot is clipped to Timber; the full pasted output supplies Door
and Elbow evidence. The Window screenshot shows the end of the plan; full pasted
output supplies the complete six SET actions. The incomplete-coverage screenshot
does not independently show every assignment. Do not infer unshown content from it.

Observed final Door parameter: canonical GUID, Type, Text, Identity Data,
formula=false, writable=true. Actual values include DOOR-INT-2480 on 24" x 80"
and DOOR-INT-3080 on 30" x 80". Family SKIPPED is expected because it contains
one NO_CHANGE and one preserved request, with no ADD/SET.
Elbow uses Instance despite the canonical GUID. Timber's actual shared GUID is
2a34579b-a651-42e1-ba25-6deb7bf530f6. Null values in conflicting snapshots are
unread/unknown and must not be reported as verified empty parameter values.

## Reproducible inputs and safe restored state

- Approved Window values: config/type_values.csv (six rows).
- Empty input: tests/inputs/m01-empty.csv.
- Incomplete Window coverage: tests/inputs/m01-incomplete-coverage.csv.
- Combined checks: tests/inputs/m01-final-preview.csv.

All relative_path fields are relative to the configured controlled-family root.
The final input contains __P06_DRY_RUN_ONLY__: synthetic preservation/conflict
test data, never approved production write values. Use these test inputs only
with dry_run=true. Execution remains restricted to independent working copies.

After the final run, config/change_rules.json was restored to config/type_values.csv.
dry_run=true and overwrite_existing=false remain unchanged.
No Transaction, SaveAs or reopened-output validation was performed in these checks.
The observed dry-run branch returns before batch execution; this is code-path
evidence, not an instrumented trace of Autodesk Transaction calls.
No live cancellation or independent open-document-set recording is claimed.

## Preservation

docs/evidence/m01-fixture-preservation.csv records 13 matching before/after hashes
around the final combined run, also matching the baseline manifest.
Earlier checks matched the same manifest before the Window/incomplete runs.
The final output's Door/Elbow/Timber source hashes match those immutable copies.
No Revit fixture was modified. Hashes prove byte preservation, not absence of
all transient in-memory activity. Temporary ignored output folders contain only
test inputs and hash records; they are not generated execution reports or output RFA.

## Acceptance boundary and remaining work

M01's agreed focused local preview review is closed. This is not full execution
of every variant in the 27-case project matrix. tests/expected_results.csv uses
PASS_PREVIEW or explicit partial statuses so multi-stage cases are not promoted
to full write acceptance. Other application cases remain NOT_RUN.

Locally pending: malformed/duplicate/traversal variants, unknown targets, formula/
writability/type incompatibilities, already-open protection, stale preview and
cancellation. These remain listed for automated/adaptor coverage and later relevant
local acceptance, without repeating all variants manually. Cloud test claims do
not certify live Autodesk behavior.
At the M01 snapshot, M02-M06 local acceptance was pending; the M02 record below supersedes that status for its exercised paths.
Do not proceed to the next milestone without approval. No production readiness,
measured savings, full project REVIT_TESTED or successful M05 integration is claimed.

Recommended validation commit: docs(p06): record focused M01 local preview validation.

## M02 - agreed local addition and rollback scope closed, 2026-12-15

Production runtime is unchanged from 13cc3a3 plus the main merge fef1f65.
The separate M02 Rollback TEST ONLY button is a local test harness, not a
production failure switch. Its source compiled with installed IronPython
2.7.12.0 in native Windows PowerShell; no standalone suite was rerun.

### Record M02-01 - successful addition

Run e1e144a6-c505-4766-8553-381a890d4f4f:
- Input: independent working Window, same baseline bytes as P06-F02.
- Confirmed plan: one ADD and six SET with the six user-approved Window codes.
- Actual changes.csv: COMMITTED_SAVED_VERIFIED, transaction Committed,
  save SAVED, verification VERIFIED.
- Source and final source hash: 7bf258e27ec235ccb370494f86adbd89f0d366ea7d89a76bf8482d8a2f732df4.
- Reopened output hash: 181070f07b874adb49accc51f515a54065c1602df2d4c44b7606ba0dfb23ceaf.
- The production reopened-document check validated canonical GUID/Text/Type/
  Identity Data and the full expected type-value map. This is automated Revit
  evidence, not an independent manual Family Types/GUID capture.
- User confirmed the global Shared Parameters selection still referred to the
  Project 05 config/shared_parameters.txt file supplied before the run.

Evidence: m02-success-plan.csv, m02-success-changes.csv in docs/evidence;
screenshots/06-m02-01-execution-confirmation.png and 06-m02-02-saved-verified.png.
These successful value/save/reopen results may be reused for M03; no repeat
execution is needed solely to duplicate evidence.

A separate run 07e01055-b5f5-421c-8b1a-cf3f409a3864 recorded CANCELLED / DECLINED,
NOT_STARTED, NOT_SAVED, NOT_RUN and unchanged source bytes.
See docs/evidence/m02-declined-changes.csv. This confirms declined confirmation,
not cancellation between files or cancellation during a transaction.

### Record M02-02 - actual post-ADD rollback

Test run 895142c4-f2ab-4e03-a9c5-3a9b392b8e21 used the production writer.modify,
selected and transact functions with a test adapter that raised InjectedFailure
only after Revit.add successfully created the parameter in memory.

Actual report:
- parameter_absent_before=true; parameter_added_before_failure=true.
- expected_failure_observed=true; transaction and transaction_status_after=RolledBack.
- parameter_absent_after_rollback=true; snapshot_restored=true.
- close=CLOSED_WITHOUT_SAVE; assign_calls=0; save_calls=0.
- shared_selection_restored=true compares the exact initial value in memory.
- working_preserved=true; fixture_preservation=MATCH for all 13 resources.

Evidence: docs/evidence/m02-rollback-check.json and
screenshots/06-m02-03-rollback-pass.png.
Current independent hash reads also match all 13 baseline resources and the
disposable rollback source. See docs/evidence/m02-fixture-preservation.csv.
The disposable RFA is only an unchanged test input, not a modified saved output.

### Scope and restored state

The agreed M02 addition and post-ADD rollback checks passed in local Revit.
No post-SET rollback, failed rollback, commit failure, save failure or independent
document-set acceptance is inferred. Those paths retain their explicit pending
status for appropriate adapter/later milestone coverage.
No assertion of complete project acceptance or general production readiness.

Configuration is dry_run=true, overwrite_existing=false, with the working-family
root and approved six-row CSV selected. Preserved sources and runtime production
modules were not edited. Test artifacts and source are prepared locally; no
new commit or push is implied by this validation record.

Next: M03 values/save/reopen review, reusing the successful output above.
Proceed only with user approval.
Recommended validation commit: test(p06): verify local addition and post-add rollback.

M02 delivery note: after the passing run, the test button was moved out of the
active extension to tests/local-harness/M02 Rollback Check.pushbutton/.
It remains reproducible following tests/M02_ROLLBACK.md. Only project-root/lib
discovery changed for relocation; production modules and rollback assertions
remain unchanged. The relocated harness is syntax-checked, not live-rerun.

## M03 - agreed values/save/reopen and overwrite scope closed, 2026-12-15

Production source unchanged. Two evidence records reuse existing successful work.

### Record M03-01 - distinct saved type values

Reuse M02 successful run e1e144a6-c505-4766-8553-381a890d4f4f and its
COMMITTED_SAVED_VERIFIED report instead of repeating the six-value assignment.
The operator opened that independent saved output in Family Types:
- 24" x 36": WIN-FIX-2436.
- 36" x 60": WIN-FIX-3660.
Both screenshots show Portfolio_ContentCode under Identity Data.
See screenshots/06-m03-01-window-2436.png and 06-m03-02-window-3660.png.
Only these two types have independent manual captures; all six values were
checked by the production automated reopened-document verification.
The operator closed the family; the original verified output hash still matches
181070f07b874adb49accc51f515a54065c1602df2d4c44b7606ba0dfb23ceaf.

### Record M03-02 - explicit single-target overwrite and unlisted preservation

User explicitly approved WIN-FIX-2436-R1 for Window 24" x 36".
An independent copy of the verified M02 output was placed under
outputs/m03-overwrite/input/. A separate one-row CSV selected that type.
The main six-row approved CSV was not edited.
Preview with dry_run=true and overwrite_existing=true returned one SET /
OVERWRITE, old WIN-FIX-2436, new WIN-FIX-2436-R1, family READY and no ADD.
The operator then confirmed the newly generated execution plan.

Run ba9535b1-5b43-4bf0-bfd6-8021f4a014f3:
- One SET / OVERWRITE, explicit policy True.
- Transaction Committed; save SAVED; verification VERIFIED.
- Terminal status COMMITTED_SAVED_VERIFIED.
- Input/final source hash: 181070f07b874adb49accc51f515a54065c1602df2d4c44b7606ba0dfb23ceaf.
- New output hash: e63068ef39b4aa7ee0402c12dade61122c194722e8db2e4130406f92cf85e989.

The production verifier compares the entire reopened type-value map against the
preview snapshot plus the requested assignment. Its VERIFIED result therefore
covers the revised target and all five unlisted values. No independent manual
capture of the revised output is claimed or required by this focused review.

Evidence: docs/evidence/m03-overwrite-plan.csv, m03-overwrite-changes.csv;
screenshots/06-m03-03-overwrite-preview.png and 06-m03-04-overwrite-verified.png.
Reproducible values: tests/inputs/m03-overwrite.csv, relative to a separately
prepared compatible input root. Never run it against missing-parameter originals
without full ADD coverage. Never overwrite the earlier verified outputs.

### Preservation, restored state and remaining scope

Independent hash checks confirm all 13 baseline resources, the prior M02 output,
the M03 input and the new output agree with their recorded revisions.
See docs/evidence/m03-fixture-preservation.csv.
Safe configuration restored: working-family root, main approved Window CSV,
dry_run=true, overwrite_existing=false, overwrite_output=false.

The agreed local M03 normal write/SaveAs/reopen/explicit-overwrite review passed.
Destination collision, SaveAs exceptions, reopen mismatch/failure and post-SET
rollback are not promoted to local PASS; retain adapter/later acceptance coverage
and explicit NOT_RUN statuses where appropriate. No new standalone suite was run.
M04-M06 local batch/re-audit/final acceptance remains pending.
No commit or push is implied. Proceed to M04 only with user approval.
Recommended validation commit: test(p06): verify saved type values and explicit overwrite.

## M04 - focused batch/recovery/repeat review, 2026-12-15

Production runtime unchanged. Three evidence records: actual mixed Revit run,
actual repeated Revit run, and controlled-adapter cancellation/recovery checks.
The adapter result is not live Revit UI acceptance.

### Record M04-01 - mixed input batch in Revit

Five independent byte-preserved copies under outputs/m04-mixed/input:
Door, Elbow, intentionally invalid text RFA, Timber, Window.
Window requests the six approved codes; Door requests its verified existing code.
Conflict targets use __P06_BLOCKED_TEST_ONLY__, never production values.
__INVALID_FILE_TEST_TARGET__ is an explicitly synthetic CSV target, not claimed
metadata from the invalid file. Reproduction input: tests/inputs/m04-mixed.csv.

Run fd0ceb04-fba5-45e0-b5b4-774af2a9a249:
- Door NO_CHANGE, NOT_STARTED / NOT_SAVED.
- Elbow CONFLICT (BINDING in plan), NOT_STARTED / NOT_SAVED.
- invalid-family.rfa ERROR / PREFLIGHT_Exception, NOT_OPENED / NOT_SAVED.
- Timber CONFLICT (GUID in plan), NOT_STARTED / NOT_SAVED.
- Window COMMITTED_SAVED_VERIFIED, Committed / SAVED / VERIFIED.
Counts: one no-change, two conflicts, one error, one saved/verified.
Exactly one RFA exists in this run's copies directory: Window-Fixed.rfa.
Output SHA-256: 108ad095a61e2e78d3b4ba3925bbd89bb1097b013a5070fa633284ca129bd334.

Deterministic order puts the invalid record before Timber and Window. Their
terminal rows and Window success demonstrate continuation after recoverable
input rejection. This is not a live injected failure after Transaction/SaveAs.
No source changed. Evidence: m04-mixed-plan.csv, m04-mixed-changes.csv and
m04-mixed-input-preservation.csv in docs/evidence; screenshots/06-m04-01-mixed-preview.png
and 06-m04-02-mixed-confirmation.png. The pasted final output and saved CSVs
provide completion evidence; the screenshots show preview/confirmation only.

### Record M04-02 - actual idempotency on corrected output

Input root is the verified copies directory from the mixed run, with the same
six approved Window values and overwrite disabled.
Run ee58d376-cdde-44fa-96d1-bf225d01602e:
- Six NO_CHANGE / EQUAL actions.
- One terminal NO_CHANGE, Transaction NOT_STARTED, save NOT_SAVED.
- Empty output-relative path and output hash; zero generated RFA in the run.
- Input hash before and after still equals the mixed output revision above.
The run writes report tables only. This proves semantic idempotency on corrected
outputs, not byte identity between differently saved family revisions.
Evidence: docs/evidence/m04-repeat-plan.csv and m04-repeat-changes.csv,
screenshots/06-m04-03-repeat-no-change.png; input tests/inputs/m04-repeat.csv.

### Record M04-03 - controlled cancellation and recovery

The existing test_batch.py was executed locally with CPython 3.12.14:
five tests passed in 0.188 seconds; see docs/evidence/m04-batch-tests.txt.
No new tests or test buttons were added.

test_cancel checks DECLINED for the whole batch and cancellation before index 1:
one completed synthetic family is retained; three remaining rows are CANCELLED.
test_mixed_and_repeat checks two successful synthetic outputs around a save
failure and conflict, unchanged sources, and repeated no-change/no-save behavior.
test_preflight checks protected/invalid synthetic inputs with later successes.
test_stop checks changed inputs and uncertain rollback trigger a safety stop.
test_dry checks no output folder is created by the batch dry-run path.

These are controlled-adapter policy checks, not Autodesk API results. Live
progress-bar cancellation and a live post-save failure in a mixed Revit batch
remain NOT_RUN. The focused review uses deterministic adapter coverage for
those branches rather than requiring repeated timed manual clicks or new RFA.

### Preservation and status

All 13 fixture hashes match the baseline after these checks. All five mixed
inputs matched their before/final-source hashes. The repeat input was not saved.
See docs/evidence/m04-fixture-preservation.csv and the per-run reports.
Restored safe configuration: working-family root, approved main CSV,
dry_run=true, overwrite_existing=false.

M04's focused mixed/repeat review and local controlled-adapter checks passed
within the evidence boundaries above. Do not claim all 27 scenarios, live UI
cancellation or general batch-failure recovery have complete Revit acceptance.
M05/M06 remain pending. No automatic commit/push or milestone advancement.
Recommended validation commit: test(p06): verify mixed batch repeat and cancellation policy.

## M05 - real before/after export integration, 2026-12-15

The operator used the existing external Family Library Auditor in Revit on the
verified Window output of P06 mixed run fd0ceb04-fba5-45e0-b5b4-774af2a9a249.
P05 code/configuration were not modified or imported by P06. Integration uses
versioned files only. No repeat baseline audit was necessary because source
revisions exactly match the verified P05 baseline dataset.

Before: 2ddd2766-07c6-43e6-b49e-39ed5c636a73, library p05-mixed.
After: d0902983-086a-4925-8ea0-101b5a9b6cc1, library p06-m04-verified.
Schema 1.0.0; residential-bim-content standard 1.0 in both datasets.
Different logical library IDs are validated within each dataset; comparison uses
explicit relative-path/revision lineage rather than assuming identical file IDs.

### Observed re-audit and independent export checks

Screenshot 06-m05-01-window-reaudit.png shows:
- One family COMPLETED with compliance PASS, CLOSED_WITHOUT_SAVE and UNCHANGED.
- Six definition-level PASS results: existence/shared/GUID/Text/scope/group.
- Six per-type nonblank-value PASS results.

All seven after export files were copied independently with SHA-256 comparisons.
All five table counts/run IDs match manifest, and audit.json identities/counts
match manifest. Actual after counts: families 1, types 6, parameters 45,
values 270, findings 12. All 12 findings are PASS. The six canonical shared
parameter values exactly match the user-approved Window CSV.

After audit JSON records document identity PRESERVED, no read/close errors,
COMPLETED / PASS and unchanged before/after hash
108ad095a61e2e78d3b4ba3925bbd89bb1097b013a5070fa633284ca129bd334.
This equals the P06 saved output hash and current file bytes.
All 13 preserved P06 fixture hashes still match.

### Actual consumer comparison

The production p06.audit module ran offline under CPython 3.12.14 against the
real before/after datasets and P06 change log. Exact headers, run/library/file
identities and applicable hash lineage passed validation. All five P06 source
revisions match the before family table; Window matches the actual after revision.

Result: FIXED 1, OPEN_CONFLICT 20, UNASSESSED 24; no REGRESSION rows.
Only Window R-PARAM-EXISTS has a comparable FAIL -> PASS pair.
The other now-PASS checks had NOT_APPLICABLE before or new type targets; do not
count them as separately fixed failures. OPEN_CONFLICT describes retained rows
for Elbow and Timber, not 20 failed checks. No after export is fabricated for
blocked, unchanged or invalid inputs.

Evidence: docs/evidence/m05/README.md, comparison.csv, comparison-summary.json,
before/after comparator inputs, provenance, exact standard and P06 lineage CSV.
Full raw seven-file snapshots remain in ignored outputs/m05-reaudit/.
Documentary JSON copies have trailing whitespace normalized without value changes.
No source export or family file was edited.

### Acceptance boundary

The actual P05 producer -> versioned export -> P06 comparison path passed for
one corrected Window and retained unresolved conflict lineage. This closes the
agreed focused M05 integration record. It does not certify every producer schema,
a complete manual parameter inventory, after results for unprocessed families or
general cross-version compatibility. M06 final acceptance remains pending.
No standalone test suite was rerun; this was an actual dataset integration check.
Safe defaults remain dry_run=true and overwrite_existing=false.
No commit, push or advancement to M06 is implied by this record.
Recommended validation commit: test(p06): verify real before-after audit integration.

## M06 - automated/static acceptance review, 2026-12-15

The full standalone suite was run locally. Initial result: 19 discovered,
17 passed, 1 failed, 1 skipped. The failing test assumed the real CSV was still
header-only. test_plan.py now uses a temporary isolated config/definition/CSV
for both empty rejection and successful value loading, preserving real inputs.
The repeated suite finished with 18 passed, 1 Windows symlink test skipped and
zero failures. All eight production sources also compiled with installed
IronPython 2.7.12.0. No production source or fixture was changed.
All 13 baseline hashes and sizes matched again.

Evidence: docs/evidence/m06/standalone-suite.txt, ironpython-syntax.txt and
fixture-preservation.csv. tests/expected_results.csv now distinguishes local
Revit results from locally passing controlled-adapter cases.

See ACCEPTANCE_SUMMARY.md. M06 is PARTIAL: T27's five-distinct-positive-family
Revit batch is still NOT_RUN; its existing test only demonstrates adapter policy.
Missing approved values for four additional positive families prevent an honest
five-family execution. No performance benchmark, demo or complete production
acceptance is claimed. No new milestone, commit/push or cleanup is automatic.

## M06 - five-positive-family criterion completed, 2026-12-15

This record supersedes the earlier M06 partial status for T27.
User approved reuse of documented P05 codes plus CAB-BASE-1000MM, CAB-BASE-36,
STR-TIMBER-6X12 and PLB-ELB-PVC-SCH40. Existing six Window codes were reused.
Five independent input copies came from original baselines, not the conflicting
controlled families. Read-only preview confirmed actual original type names and
complete 29-target coverage: Cabinet 10, Door 5, Elbow 1, Timber 7, Window 6.
All five plans were READY, each with one ADD and the approved per-type SET steps.

Actual Revit run 92bd8a12-e398-41ca-83c5-574130b702ff:
- Five distinct COMMITTED_SAVED_VERIFIED results.
- Every row: Transaction Committed, save SAVED, verification VERIFIED.
- Five ADD actions and 29 exact approved SET actions.
- Exactly five independent RFA outputs; no originals or inputs overwritten.
- Current input/final-source hashes match the five original-derived baselines.
- Each output hash matches its verified revision in changes.csv.
- All 13 immutable fixture hashes still match the original manifest.

Evidence: docs/evidence/m06/five-positive-{preview,plan,changes,lineage}.csv,
value-approval-provenance.csv, final-fixture-preservation.csv;
tests/inputs/m06-five-positive.csv and
screenshots/06-m06-01-five-verified-copies.png.
The after-save checks are performed by the production reopened-document verifier.
No independent manual screen capture of every one of the 29 values is claimed.
Controlled negatives remain separate and retain their earlier mixed-run evidence.
The original-versus-controlled distinction is essential: the original Elbow and
Timber inputs had no conflicting target definition and passed ADD preflight.
The tool did not convert or replace the controlled conflicts.

M06 focused technical acceptance is complete with the limits retained in
ACCEPTANCE_SUMMARY.md. No manual benchmark/performance savings, demo video,
clean-machine installation or unsupported API paths are claimed.
The prior 18 passing tests/1 skip and eight-source syntax checks remain current;
only test artifacts/documentation/config selection changed since those checks.
Safe configuration restored: working input root, main approved Window CSV,
dry_run=true, overwrite_existing=false, overwrite_output=false.
All 29 approved final-batch values remain reproducible in the dedicated test CSV.
Final repository consolidation, commit/push and delivery approval are separate.
Recommended validation commit: test(p06): complete final five-family local acceptance.
