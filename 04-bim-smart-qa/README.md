# BIM Smart QA Auditor

Configurable model quality checks for Autodesk Revit.

**Status:** M05 profile picker and Default audit verified in Revit. Alternative profiles have passed local checks and await Revit validation.

Project 04 extends the door QA concept of Project 01 into a read-only, category-aware auditor. The button inventories host model categories, runs rules for the selected categories, and produces navigable findings and an optional CSV.

## Discovery versus audit coverage

Discovery inventories eligible categories across the host model. Audit rules cover **Doors, Windows, Walls, Floors and Roofs** when present. Rooms, Furniture, Ceilings and other eligible categories appear in the inventory. Discovery excludes types, view-specific objects, non-model categories and explicit container/internal classes.

M02 provides category rules. M03 covers reporting and CSV, M04 robustness, M05 rule configuration, and M06 portfolio release.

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
| M02 | Rule engine for five categories | IMPLEMENTED; Revit validation pending |
| M03 | Interactive report and CSV export | Revit navigation and CSV contents verified. Excel import pending |
| M04 | Safety and edge cases | Timings and repeat findings verified. Live cancellation pending |
| M05 | Configurable rules | Profile picker and Default verified in Revit. Alternative profiles pending in Revit |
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
    csv_exporter.py
    profiles.py
  VDC.tab/Quality Control.panel/Smart QA.pushbutton/
    script.py
    icon.png
tests/
  run_ironpython_checks.ps1
  test_discovery.py
  test_rules.py
```

The button validates the document, displays inventory counts and lets users select one or more auditable categories present in the model. Discovery includes accessible group members across phases, design options and views. It excludes types, annotations, view-specific elements, links/imports, group/assembly containers and known datum/internal classes.

Model content is HTML-escaped. Cancellation does not produce a normal audit result. Incomplete discovery disables selection; incomplete detailed extraction produces an explicit INCOMPLETE audit with pending evaluations and uncertain duplicate coverage. Rule exceptions generate NOT_EVALUATED/REVIEW results and do not become PASS.

Actual M01 Revit evidence: extension/button loaded, category inventory shown with 5,126 processed instances, 4,149 exclusions and zero discovery errors; Doors 16 (`-2000023`) and Windows 17 (`-2000014`) selected, totaling 33 instances. These are observed tool results, not independently reconciled schedule counts. Multiple unsupported categories were visible only in inventory. [Multi-category selection screenshot](screenshots/03-multi-category-selection.png). Remaining M01 edge-case evidence is tracked in the validation log.

M02 reads instance Mark, resolves type and caches type data, and reads category-specific built-in Width/Height with length-spec checks and millimeter conversion. Absent or empty type dimensions allow instance fallback. Zero, negative, wrong-storage/spec and read-error values are retained as distinct conditions.

## Initial rules (M02)

Doors and Windows use the seven `ID` and `DIM` rules below. Walls use `ID-003`, `DIM-005` and `DIM-006`. Floors and Roofs use `ID-003`, `AREA-001` and `AREA-002`.

| Rule | Requirement | Result when unmet/unavailable |
|---|---|---|
| ID-001 | Non-empty instance Mark | Empty: FAIL/ERROR; unreadable/missing: NOT_EVALUATED/REVIEW |
| ID-002 | Unique normalized Mark within its host category | Duplicate: FAIL/WARNING; incomplete index: NOT_EVALUATED/REVIEW; empty: SKIPPED |
| ID-003 | Valid, resolvable type | Invalid/unresolved: FAIL/ERROR; lookup error: NOT_EVALUATED/REVIEW |
| DIM-001 | Width available as finite length | Unavailable: NOT_EVALUATED/REVIEW |
| DIM-002 | Width greater than zero | Non-positive: FAIL/ERROR; unavailable: SKIPPED |
| DIM-003 | Height available as finite length | Unavailable: NOT_EVALUATED/REVIEW |
| DIM-004 | Height greater than zero | Non-positive: FAIL/ERROR; unavailable: SKIPPED |
| DIM-005 | Wall length available in mm | Unavailable: NOT_EVALUATED/REVIEW |
| DIM-006 | Wall length greater than zero | Non-positive: FAIL/ERROR; unavailable: SKIPPED |
| AREA-001 | Floor or roof computed area available in m² | Unavailable: NOT_EVALUATED/REVIEW |
| AREA-002 | Floor or roof computed area greater than zero | Non-positive: FAIL/ERROR; unavailable: SKIPPED |

Duplicate comparison trims surrounding whitespace and applies Unicode uppercase while preserving interior spaces, punctuation and leading zeros. Doors and Windows never share a duplicate domain. If some category Marks or instances could not be read, observed duplicates remain findings, but apparently unique Marks are not passed as unique. Dimension rules assess parameter data rather than geometry or building-code compliance.

The local test copy is `sample-models/smart-qa-test.rvt` and is excluded by the repository's existing `*.rvt` rule. It was copied from Project 01's local Autodesk sample. The user screenshot shows a project with that name open. Baseline category counts remain unverified. Keep the source sample unchanged.

## Installation and M01 use

1. Open the dedicated test project in Revit 2024.
2. In pyRevit settings, add `04-bim-smart-qa/src/` from this checkout to the custom extension directories. Preserve the three existing project paths. Register the `src` folder, not the repository root or the button folder.
3. Save settings and reload pyRevit.
4. Open **VDC > Quality Control > Smart QA** (coffee-cup icon).
5. Read the inventory. Auditable categories show `Supported`.
6. Select the categories, click **Confirm Categories**, then choose an audit profile. Review the active rules and select **Yes** to run the audit.
7. In **Audit Results**, review counts and severity totals. In **Findings**, click an element ID to select it, or the adjacent icon to show it. Keep the audited model active.
8. Confirm **Export Findings** and choose a CSV destination. The report shows up to 500 findings. The export includes the full finding set.

The M04 report shows processing time for discovery, extraction and rule evaluation. The category summary compares discovered and extracted counts. If the scope cannot be fully read, the report identifies it as incomplete. Cancellation during processing skips the normal report and export prompt.

Git tracks the selected sample-model evidence under `evidence/exports/` and `screenshots/`. Generated CSVs saved in `tests/` are temporary until selected and moved into the evidence folder. Some original screenshots show the pyRevit account label. Review these before publication.

## Audit profiles

| Option | Rules |
|---|---|
| Default | All applicable built-in rules |
| Identity Only | Applicable Mark, duplicate Mark and valid type rules (`ID-001` through `ID-003`) |
| Choose Rules | Select applicable built-in rules for this run. Uncheck `ID-002` to skip duplicate Mark checks. |
| Load JSON Profile | Reuse a saved list of rule IDs and optionally require instance Comments by category. |

Copy [the example profile](profiles/door-comments.example.json) to a local directory and edit it as needed. Set `schema_version` to `1`, choose a `name`, list base rule IDs in `rules`, and list categories in optional `required_comments`. The allowlisted Comments parameter uses Revit's built-in instance ID and generates `TXT-001`. Blank text produces an error and unavailable text produces a review finding. Choose Rules adds missing availability prerequisites and lists them at confirmation. JSON profiles require prerequisites in the file. Available pairs are `DIM-001`/`DIM-002`, `DIM-003`/`DIM-004`, `DIM-005`/`DIM-006` and `AREA-001`/`AREA-002`. The report lists the profile and active rules. CSV v1 records its name in `ProfileName`.

Existing installations can use pyRevit Reload. [M03 validation steps](docs/TEST_PLAN.md#m03-manual-validation)

The [CSV v1 schema](docs/MASTER_GUIDE.md#72-csv-schema-v1) uses comma separation, UTF-8 with BOM and one row per finding. Units include `mm` for length and `m2` for area. In Excel, import via **Data > From Text/CSV** and set ID and Mark value columns to **Text** to preserve long IDs and leading zeros. The writer prefixes spreadsheet formula-like text with an apostrophe and requires confirmation before replacing an existing file.

## Automated checks

Run from the repository root in Windows PowerShell:

```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\04-bim-smart-qa\tests\run_ironpython_checks.ps1
```

The runner loads the installed pyRevit IronPython 2 engine. Override `-EngineDirectory` if the installation uses a different location. The local suite covers discovery, rules, report link formatting and CSV writes. The user demonstrated duplicate Mark detection in Revit. Live M03 navigation and Excel import remain pending.

## Planned boundaries

- Category selection within the host project document.
- No transactions, model edits, automatic fixes, linked-model audits or external services.
- Findings and evaluation coverage remain distinct; unavailable data must not become a false PASS.
- Incomplete audits with findings require confirmation before export. The CSV flags the execution status on every finding row.
- Gates require evidence and user approval before the next milestone. The user authorized a local Project 04 implementation/documentation commit; this does not approve M02 as verified in Revit or authorize push/merge.
