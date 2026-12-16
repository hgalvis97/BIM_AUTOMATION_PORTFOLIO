# Batch Family Parameter Manager

Status: **IMPLEMENTED / STATIC_CHECKED / PURE_TESTED (Cloud). M01-M06 focused technical acceptance completed; 18 local standalone tests passed, 1 skipped. Known limitations documented.**

Target: Revit 2024.3, English UI, pyRevit 7.1, IronPython, Windows.
Branch feature/06-family-parameter-manager, from main eff18a9.
Read [acceptance summary](docs/ACCEPTANCE_SUMMARY.md) and [Milestone review](docs/MILESTONE_REVIEW.md) before running.
M01-M06 results and preservation evidence are recorded in [local validation](docs/LOCAL_VALIDATION.md). Saved type values, post-ADD rollback and explicit overwrite passed their exercised local checks; exceptional write paths remain pending.

## Approved MVP

ADD, SET, NO_CHANGE, SKIP, CONFLICT for canonical Portfolio_ContentCode shared
Text/Type. Fill missing/empty; preserve differing values unless explicit overwrite.
Block incompatible definitions, formulas and non-writable targets per family.
Never replace/delete/rename/convert. Require dry run, confirmation, rollback,
independent outputs, reopening verification and idempotency.
See [technical plan](PLAN.md) and [input contract](docs/INPUT_CONTRACT.md).

## Prepared layout

- src/FamilyParameterTools.extension/: pyRevit button and lib/p06 modules.
- config/: two definition TXT, policy JSON and header-only real CSV.
- examples/: explicitly synthetic values CSV for adapter tests.
- tests/: 13-resource manifest, type evidence, expected results and local instructions.
- docs/: environment, input contract, Cloud handoff and export-contract snapshot.
- screenshots/: reserved for future P06 evidence.
- sample-models/01-original-families/: five preserved original RFA.
- sample-models/02-controlled-test-families/: five independent controlled copies.
- sample-models/03-edge-cases/: one intentionally invalid text RFA.
- sample-models/02-working-families/: ignored future disposable working inputs.
- outputs/: ignored future independent run outputs.

Exactly 11 RFA are eligible for Git tracking; all backups and other RFA remain
ignored. .gitattributes prevents text conversion of fixtures and definitions.
No staging, commit, push or merge during preparation.

## Readiness

[Environment](docs/test-environment.md) identifies remaining type/value inputs.
The real CSV contains six explicitly approved Window codes; dry_run=true remains the default.
Reuse P05 inspection evidence; do not repeat completed preparation.
Project 05 verified exports supply actual type names; the M01 output also verifies the six Window types.

[Expected matrix](tests/expected_results.csv): 27 scenarios with explicit preview, partial and NOT_RUN statuses.
[Controlled adapters](tests/ADAPTER_SCENARIOS.md) describe failures without new RFA.
[Local instructions](tests/LOCAL_VALIDATION.md) cover milestones M01-M06.
The [Cloud handoff](docs/CODEX_CLOUD_HANDOFF.md) records historical M00 scope.
M01–M06 implementation follows separate build authorization. Live acceptance
and integration with verified P05 exports remain pending.

## Standalone validation

Run from this project on CPython 3.12 in PowerShell.

```powershell
$env:PYTHONPATH = "src/FamilyParameterTools.extension/lib"
python -B -m unittest discover -s tests -v
```

Cloud ran 19 tests on CPython 3.12. Static inspection used the XML reference
in Nice3point.Revit.Api.RevitAPI 2024.3.30 (net48), including AddParameter,
Set, HasValue, AsString, OpenDocumentFile, SaveAs and Close. No external
runtime packages are required. IronPython, pyRevit UI, actual model metadata,
rollback and file behavior require local verification. See the review for
installation, expected results and a PowerShell preservation check.

## Reports

Dry run displays JSON in the pyRevit output window. Each execution review uses
a fresh plan. A declined execution records cancellation without writing RFAs.
An execution run creates outputs/<UUID>/ with UTF-8 CSV, comma delimiter,
standard CSV quoting, CRLF and no BOM. Import fields as text. Never interpret
untrusted values as spreadsheet formulas.

- change_plan.csv records one row per action with run, path, source SHA-256,
  shared key, overwrite policy, exact type and requested and previous values.
  Empty type means family scope. old_status distinguishes missing, unset,
  empty, present, unknown and N/A.
- changes.csv records one terminal result per path. Join on run_id and
  relative_path. Transaction, save and verification are separate stages.
  Empty hashes indicate unavailable bytes. elapsed_ms measures family processing.
  output_relative_path is relative to copies/ within the run.
- Only COMMITTED_SAVED_VERIFIED is eligible for re-audit. Reconcile final and
  preview hashes. Inspect errors and any unverified artifacts before reuse.
  Invalid inputs or a fatal preview stop may end before reports are created.
