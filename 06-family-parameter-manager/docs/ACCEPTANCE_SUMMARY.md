# Acceptance Summary

Recorded 2026-12-15. M01-M06 focused technical acceptance completed.
Evidence and boundaries are in [validation](VALIDATION.md). This does not certify
production readiness, every Revit API failure mode or compatibility beyond the
observed Revit 2024.3 / pyRevit 7.1 / IronPython environment.

## Verified results

| Layer | Result | Limit |
|---|---|---|
| CPython 3.12.14 suite | 18 passed, 1 skipped, 0 failures; 19 discovered | Adapters do not execute Autodesk |
| Installed IronPython 2.7.12.0 | All 8 production sources compiled | Syntax only |
| Fixture integrity | All 13 SHA-256 and byte sizes preserved | Hashes identify bytes |
| M01 local Revit | Input rejection, ADD/SET preview, coverage blocking, equal/preserve and definition conflicts | Other variants use adapter coverage |
| M02 local Revit | Successful ADD, actual post-ADD rollback, restored shared selection | No live failed rollback/commit |
| M03 local Revit | Distinct saved values, reopen verification, explicit overwrite and unlisted-value preservation | Save/reopen failures use adapters |
| M04 local Revit | Mixed batch isolation and idempotency | Live progress-bar cancellation unexecuted |
| M05 real exports | One comparable FAIL-to-PASS correction; Window after audit 12 PASS checks | Only Window has a real external after audit |
| M06 local Revit | Five distinct original-derived inputs produced five verified copies; 29 values | Independent verification uses the tool's actual reopen check |

Final positive run: 92bd8a12-e398-41ca-83c5-574130b702ff.
Cabinet 10 types; Door 5; Elbow 1; Timber 7; Window 6.
Five ADD and 29 approved SET; all transactions Committed, saves SAVED and
reopen checks VERIFIED. Exactly five independent output RFA, matching recorded
output hashes. All five inputs and all 13 baseline resources remain unchanged.
Prior mixed tests separately demonstrate GUID/scope conflicts and invalid input
isolation. Original Elbow/Timber inputs were used for the positive run, not their
deliberately conflicting controlled copies. No definitions were replaced/converted.

## Test correction and evidence interpretation

The first full suite run failed a stale test that expected the real CSV to be
empty. The test now uses isolated temporary inputs for empty rejection and valid
loading. Production runtime and approved values were not changed by that fix.
The repeated suite passed 18 tests; the Windows symlink test remains skipped.
Do not describe 19 passed tests or 19 actual Revit checks.

The actual p06.audit comparison consumed real P05 exports with source/output
lineage. It counted one existing FAIL as FIXED. Newly evaluable PASS checks were
not counted as additional fixes. Two blocked families remain OPEN_CONFLICT.
No after audit was fabricated for those families.

## Known limitations and unexecuted work

- Live progress-bar cancellation: controlled-adapter coverage only.
- Windows symlink/reparse behavior: not certified by the skipped test.
- Exceptional commit/SaveAs/reopen/close/failed-rollback paths: coverage varies;
  see the matrix's explicit adapter/local statuses.
- Present-empty-value update has adapter coverage, not a dedicated real Cabinet
  blank-value execution. Final Cabinet addition does not substitute for that case.
- No manual timing benchmark or measured productivity/savings claim.
- No final demo recording or independent clean-machine installation certification.
- External P05 re-audit after correction covers Window, not all final five outputs.

## Safe configuration and delivery

dry_run=true, overwrite_existing=false, overwrite_output=false.
Main CSV retains six approved Window codes. The approved 29-row final-batch
input is tests/inputs/m06-five-positive.csv with original-derived type evidence.
Disposable inputs/raw outputs stay ignored; selected evidence is retained.
The rollback harness is kept under tests/local-harness, outside the active ribbon.
P05 integration consumes versioned files, not P05 modules.

Documentation consolidation and reviewed historical-file removal are complete. Do not delete
essential reproduction/evidence or change Git history. Commit/push, main merge
and worktree removal require the user's applicable authorization.
