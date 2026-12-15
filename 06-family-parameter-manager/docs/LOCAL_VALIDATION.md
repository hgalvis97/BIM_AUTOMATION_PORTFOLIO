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
M02-M06 local write/rollback/save/reopen/batch/re-audit acceptance remains pending.
Do not proceed to the next milestone without approval. No production readiness,
measured savings, full project REVIT_TESTED or successful M05 integration is claimed.

Recommended validation commit: docs(p06): record focused M01 local preview validation.
