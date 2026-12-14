# Batch Family Parameter Manager

Status: **Test preparation complete; automation not implemented.**

Target: Revit 2024.3, English UI, pyRevit 7.1, IronPython, Windows.
Branch feature/06-family-parameter-manager, from main eff18a9.
No executable entry point, parser, planner, adapters or tests exist yet.
No P06 Revit application tests or family modifications have occurred.

## Approved MVP

ADD, SET, NO_CHANGE, SKIP, CONFLICT for canonical Portfolio_ContentCode shared
Text/Type. Fill missing/empty; preserve differing values unless explicit overwrite.
Block incompatible definitions, formulas and non-writable targets per family.
Never replace/delete/rename/convert. Require dry run, confirmation, rollback,
independent outputs, reopening verification and idempotency.
See [technical plan](PLAN.md) and [input contract](docs/INPUT_CONTRACT.md).

## Prepared layout

- src/FamilyParameterTools.extension/: placeholders for future runtime.
- config/: two definition TXT, policy JSON and header-only real CSV.
- examples/: explicitly synthetic values CSV for future adapter tests.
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
The real CSV is intentionally empty; no desired values were assumed.
Reuse P05 inspection evidence; do not repeat completed preparation.
Recorded UI labels are not fabricated complete saved inventories.

[Expected matrix](tests/expected_results.csv): 27 application scenarios, all NOT_RUN.
[Controlled adapters](tests/ADAPTER_SCENARIOS.md) describe failures without new RFA.
[Local instructions](tests/LOCAL_VALIDATION.md) cover milestones M01-M06.
[Cloud handoff](docs/CODEX_CLOUD_HANDOFF.md) requires separate implementation
authorization. The user has authorized committing and pushing this preparation
package; select this branch in Cloud after the push is confirmed.

No P05 source-code dependency exists. M05 references a documented export contract
snapshot and remains pending locally verified P05 exports.
