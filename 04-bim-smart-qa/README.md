# BIM Smart QA Auditor

Configurable model quality checks for Autodesk Revit.

**Status: M01 demonstrated in Revit; M02 implemented and locally tested, awaiting Revit validation.**

Project 04 extends the door-only QA concept of Project 01 into an independent, category-aware auditor. The planned MVP discovers host-model categories, allows supported category selection, evaluates Doors and Windows, presents navigable findings, and exports CSV. Model access will be read-only.

## Discovery versus audit coverage

**Discovery inventories eligible categories across the host model. Audit rules currently cover Doors and Windows only.** Walls, Floors, Rooms, Furniture and other eligible categories remain visible as inventory data. They cannot be audited until category-specific rules are defined, implemented and tested. Discovery does not certify every model element. Types, view-specific objects, non-model categories and explicit container/internal classes are outside its declared scope.

The agreed order is: M02 initial rules for Doors/Windows, M03 reporting and CSV, M04 robustness, M05 bounded rule configuration, and M06 portfolio release. Additional category rule packs are a post-MVP enhancement requiring a separate applicability matrix and controlled validation; M05 configuration does not automatically make all discovered categories auditable.

## Documentation

- [Master guide](docs/MASTER_GUIDE.md): original supplied specification, preserved unchanged.
- [Shared context snapshot](docs/SHARED_CONTEXT_SNAPSHOT.md): historical v2.0 reference; current repository evidence takes precedence for implementation status.
- [Preflight](docs/PREFLIGHT.md): observed environment, pending prerequisites and next steps.
- [Test plan](docs/TEST_PLAN.md): phase criteria and manual validation procedure.
- [Validation log](docs/VALIDATION_LOG.md): actual evidence and pending tests.
- [Decisions](docs/DECISIONS.md) and [changelog](CHANGELOG.md).

## Planned environment

Windows, Revit 2024.3 and pyRevit 7.1. The user confirmed the selected IronPython 2 (2712) engine by screenshot. The installed engine assemblies execute the fixtures as IronPython 2.7.12 on .NET Framework 4.8; this is not live button integration evidence. No external Python dependencies are required.

## Phase tracker

| Phase | Scope | Status |
|---|---|---|
| M00 | Repository and environment preflight | APPROVED by user, 2026-11-29 |
| M01 | Model discovery and category selection | Demonstrated; user authorized progression, remaining test gaps recorded |
| M02 | Doors and Windows rule engine | IMPLEMENTED; 34 fixture checks pass; Revit validation pending |
| M03 | Interactive report and CSV export | NOT STARTED |
| M04 | Safety and edge cases | NOT STARTED |
| M05 | Configurable rules | NOT STARTED |
| M06 | Portfolio release | NOT STARTED |

## Current structure

```text
src/SmartQATools.extension/
  lib/smartqa/
    __init__.py
    model_scanner.py
    element_extractor.py
    qa_rules.py
    rule_engine.py
  VDC.tab/Quality Control.panel/Smart QA.pushbutton/
    script.py
    icon.png
tests/
  run_ironpython_checks.ps1
  test_discovery.py
  test_rules.py
```

The button validates the document, inventories model categories, displays counts and lets users confirm one or both of Doors and Windows when present. Unsupported categories appear only in the inventory. Discovery includes accessible group members and has no phase/design-option/view filter. Types, annotations, view-specific elements, links/imports, group/assembly containers and known datum/internal classes are excluded. Counts describe this declared scope, not every internal Revit object.

Model content is HTML-escaped. Cancellation does not produce a normal audit result. Incomplete discovery disables selection; incomplete detailed extraction produces an explicit INCOMPLETE audit with pending evaluations and uncertain duplicate coverage. Rule exceptions generate NOT_EVALUATED/REVIEW results and do not become PASS.

Actual M01 Revit evidence: extension/button loaded, category inventory shown with 5,126 processed instances, 4,149 exclusions and zero discovery errors; Doors 16 (`-2000023`) and Windows 17 (`-2000014`) selected, totaling 33 instances. These are observed tool results, not independently reconciled schedule counts. Multiple unsupported categories were visible only in inventory. [Multi-category selection screenshot](screenshots/03-multi-category-selection.png). Remaining M01 edge-case evidence is tracked in the validation log.

M02 reads instance Mark, resolves type and caches type data, and reads category-specific built-in Width/Height with length-spec checks and millimeter conversion. Only absent/empty type dimensions allow instance fallback. Zero, negative, wrong-storage/spec and read-error values are retained as distinct conditions. No model edits, element navigation or CSV export are implemented; M03 adds navigation and export.

## Initial rules (M02)

Both supported categories use these seven rules; defaults are project policies rather than universal BIM standards.

| Rule | Requirement | Result when unmet/unavailable |
|---|---|---|
| ID-001 | Non-empty instance Mark | Empty: FAIL/ERROR; unreadable/missing: NOT_EVALUATED/REVIEW |
| ID-002 | Unique normalized Mark within its host category | Duplicate: FAIL/WARNING; incomplete index: NOT_EVALUATED/REVIEW; empty: SKIPPED |
| ID-003 | Valid, resolvable type | Invalid/unresolved: FAIL/ERROR; lookup error: NOT_EVALUATED/REVIEW |
| DIM-001 | Width available as finite length | Unavailable: NOT_EVALUATED/REVIEW |
| DIM-002 | Width greater than zero | Non-positive: FAIL/ERROR; unavailable: SKIPPED |
| DIM-003 | Height available as finite length | Unavailable: NOT_EVALUATED/REVIEW |
| DIM-004 | Height greater than zero | Non-positive: FAIL/ERROR; unavailable: SKIPPED |

Duplicate comparison trims surrounding whitespace and applies Unicode uppercase while preserving interior spaces, punctuation and leading zeros. Doors and Windows never share a duplicate domain. If some category Marks or instances could not be read, observed duplicates remain findings, but apparently unique Marks are not passed as unique. Dimension rules assess parameter data rather than geometry or building-code compliance.

The local test copy is `sample-models/smart-qa-test.rvt` and is excluded by the repository's existing `*.rvt` rule. It was copied from Project 01's local Autodesk sample. The user screenshot shows a project with that name open. Baseline category counts remain unverified. Keep the source sample unchanged.

## Installation and M01 use

1. Open the dedicated test project in Revit 2024.
2. In pyRevit settings, add `04-bim-smart-qa/src/` from this checkout to the custom extension directories. Preserve the three existing project paths. Register the `src` folder, not the repository root or the button folder.
3. Save settings and reload pyRevit.
4. Open **VDC > Quality Control > Smart QA** (coffee-cup icon).
5. Read the inventory. Doors/Windows show `Supported: 7 initial rules`; other rows say `Inventory only - no rules`.
6. Select Doors and/or Windows and click **Confirm Categories**. Read the scope and duplicate policy; select **Yes** to run the audit or **No** to cancel before extraction.
7. Review M02 execution status, planned/executed/pending evaluation counts, severity totals, extracted values with read states/sources, and finding IDs. Baseline and findings tables each show at most 500 rows with an explicit preview label when exceeded; full results are counted internally. This is interim validation output; navigation and CSV arrive in M03.

Existing installations only require pyRevit Reload for this code update. Follow [M02 validation steps](docs/TEST_PLAN.md#m02-manual-validation) and supply real evidence before M03. No installed settings were automatically modified during development.

## Automated checks

Run from the repository root in Windows PowerShell:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\04-bim-smart-qa\tests\run_ironpython_checks.ps1
```

The process-only execution-policy option permits the local test runner; it does not persist a policy change. The runner loads the installed pyRevit IronPython 2 engine without installing anything. Override `-EngineDirectory` if the existing installation uses a different location. Six source files compile; M01 regression fixtures and 34 M02 extraction/rule/button-flow checks passed on 2026-11-29. DB/UI are doubles. M01 ribbon/forms were demonstrated by the user; M02 actual parameter identities, values, defects and coverage remain pending Revit validation.

## Planned boundaries

- Host project document only; category selection, initially Doors and Windows.
- No transactions, model edits, automatic fixes, linked-model audits or external services.
- Findings and evaluation coverage remain distinct; unavailable data must not become a false PASS.
- CSV schema and file handling follow the master guide and remain unimplemented; HTML model text is already escaped.
- Gates require evidence and user approval before the next milestone. The user authorized a local Project 04 implementation/documentation commit; this does not approve M02 as verified in Revit or authorize push/merge.
