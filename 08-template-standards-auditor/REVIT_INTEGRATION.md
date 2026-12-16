# Local Revit integration

Automation integration: first reference execution recorded; acceptance FAIL. Remaining cases NOT_RUN.
Environment: Revit 2024.3, English UI, pyRevit 7.1, IronPython, Windows.
Manual editing screenshots are not auditor execution evidence.

Complete docs/test-environment.md. Save/close sources before recording hashes.
Preserve originals; use independent disposable copies for acceptance.
Record date, software versions, code SHA, schema/standard version, fixture hashes, steps,
expected/actual, PASS/FAIL/NOT_RUN and relative evidence paths.

| ID | Test | Expected | Actual |
|---|---|---|---|
| R01 | Extract three templates | Correct names/types and controlled scale/detail | PASS: 8 configured findings, reference run 01 |
| R02 | Disable required property control | NOT_EVALUATED with diagnostic | NOT_RUN |
| R03 | Extract two simple filters | Verified categories and rule normalization | FAIL: both filters present; both rules NOT_EVALUATED (runs 02-03) |
| R04 | Compound/inverted filter | Rule NOT_EVALUATED; independent fields retained | NOT_RUN |
| R05 | Extract shared binding | Exact GUID/name/text/binding/categories | PASS: GUID, name, text, instance and Doors/Walls match (run 03) |
| R06 | Same name, different GUID | MISSING plus EXTRA, no name match | NOT_RUN |
| R07 | Audit finished reference | Required supported rules PASS | FAIL: 17 PASS, 2 NOT_EVALUATED (run 03) |
| R08 | Audit actual target | Matches independently documented deviations | FAIL: initial target fixture differs; 12/16 specified rows match |
| R09 | Cancel/invalid source/partial extraction | Clear diagnostics; no false success | NOT_RUN |
| R10 | Repeat twice | Same findings; sources/modification state unchanged | NOT_RUN |
| R11 | Open reports in Excel | Correct encoding/quoting/nulls/Unicode/formula-like text | NOT_RUN |

Verify Revit 2024 access to templates, controlled properties, filter wrappers/case semantics,
shared GUIDs, ParameterBindings and text type mapping. Never infer API behavior from fixtures.
Use the manually prepared tests/revit_expected_results.csv; keep it separate
from synthetic expectations.

## Read-only safety

No write transactions, saving, active-model changes or closing user-open documents.
Any optional file-opening feature closes only documents it opened, without saving.
Hash closed sources before/after. Also inspect in-memory modification state: disk hash
equality alone does not establish read-only execution. Record pre-existing unsaved state.
Never use production models for these tests.

## Project 09 boundary

Reuse finalized fixtures/configuration as immutable inputs. Create independent write copies.
Preview changes; define name/GUID conflict policy; use transactions/rollback; distinguish
rollback from disk recovery; test save failures, idempotency and re-auditing.
No Project 09 implementation belongs in this project.

## Available manual candidate

The reference/target pair and candidate real standard are now supplied.
Use config/revit_template_standard.json (MANUAL_REPORTED).
The real matrix covers specified components only; other default extras are informational.
Confirm exact category set and settings before treating the candidate as REVIT_VERIFIED.
No R01-R11 test has been executed by this preparation update.

## Active delivery

Execute the original Cloud command recovered from b375462.
See docs/cloud-bundle-import.md for exact config, labels and output selection.
Source preparation is already supplied; the next required work is actual reference execution,
report reconciliation, target execution and source integrity evidence.
Manual candidate provenance stays MANUAL_REPORTED during this validation.
Statuses are updated per actual evidence below; unexecuted cases remain NOT_RUN.

## First actual reference execution

See docs/revit-reference-01.md and tests/evidence/revit-reference-01/.
10 PASS, 2 MISSING, 0 MISMATCH, 7 EXTRA, 1 NOT_EVALUATED, 0 ERROR.
Execution is established; overall reference acceptance failed. R08 target, R10 repeatability
and all other unexecuted cases remain NOT_RUN. Do not infer full project acceptance from
the successful command execution or the 83.33% evaluated compliance.

Run 02: see docs/revit-reference-02.md; 12 PASS, 1 MISSING, 2 NOT_EVALUATED, 7 EXTRA.

Latest reference result: see docs/revit-reference-03.md; 17 PASS, 2 NOT_EVALUATED, 7 EXTRA. Reference acceptance remains FAIL.

Actual filter diagnostic confirms Revit 2024.3.30/build 24.3.30.11 and single-child AND wrappers; see docs/revit-filter-diagnostic-01.md. Reader correction is implemented; R03/R07 acceptance awaits an actual rerun after Reload.

Latest required reference acceptance: PASS, run b481fe8d-0dee-4dea-8b71-d64e07795eb7.
See docs/revit-reference-04.md. Actual normalization succeeds for both required rules.
R08 target and R10 repeatability remain NOT_RUN; other unexecuted matrix cases retain
their status. This is reference acceptance for configured fields, not full M06 completion.

Initial target runs are preserved in docs/revit-target-initial-runs.md. The second run has the correct label but swaps the intended missing/modified template identities; 12/16 specified rows match. Correct the target fixture, then rerun. No expected matrix was changed.
