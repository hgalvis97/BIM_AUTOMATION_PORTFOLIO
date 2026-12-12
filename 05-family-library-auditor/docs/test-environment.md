# Test Environment & BIM Standards

## Scope and status

M00 establishes test data and acceptance criteria for the Revit Family Library Auditor. The residential construction scenario covers architecture, structure and mechanical/plumbing content with varied metadata and parametric behavior. It uses a synthetic portfolio standard, with no company-specific rules.

The five controlled conditions were prepared manually in Revit by the user. Their exact saved contents have not been independently verified through the Revit API. M01 now implements the discovery UI and structural configuration validation. Document reading, standards evaluation and reporting remain unimplemented. No Revit integration tests have run; see [M01 acceptance](../tests/M01_MANUAL.md).

## Development environment

Target: Autodesk Revit 2024.3, English UI, pyRevit 7.1, IronPython, Windows, Visual Studio Code, Git and GitHub. Branch: `feature/05-family-library-auditor`.

[ENVIRONMENT.md](ENVIRONMENT.md) separates the target from observed installation evidence. English UI is visible in supplied screenshots. Exact Revit update, active pyRevit attachment and runtime still require local confirmation. Registry restrictions prevented complete CLI attachment inspection. GitHub read/write access was verified previously; this finalization remains uncommitted and unpublished pending staged review.

## Selected residential library

The same filenames exist in `sample-models/01-original-families/` and `sample-models/02-controlled-test-families/`:

| Filename | Reported category | Discipline | Preparation observations |
|---|---|---|---|
| `Door-Interior-Single-Flush_Panel-Wood.rfa` | Doors | Architecture | Type catalog and dimensional parameters; evidence includes a 24-inch by 80-inch type |
| `Window-Fixed.rfa` | Windows | Architecture | Six loaded types reported during preparation |
| `Base Cabinet-Double Door.rfa` | Casework | Architecture | Width, Height, Depth and material parameters reported |
| `Elbow - PVC - Sch 40.rfa` | Pipe Fittings | Mechanical / Plumbing | One Standard type, instance defaults, formulas and lookup tables reported |
| `Timber.rfa` | Structural Framing | Structure | Seven loaded types reported during preparation |

Reported counts and category labels are context, not verified saved-file inventories. Exact type counts, affected type names, values and language-independent category identifiers remain pending local verification. Earlier door screenshots showed different current types; none establishes the complete saved inventory. Do not derive actual dimensions from type names.

## Acquisition workflow and type catalogs

1. Open a practice project and select Insert > Load Autodesk Family.
2. Search for each individual family in the appropriate available English content region. Do not install a full content package for this sample.
3. Select the desired catalog entries when a type catalog is offered.
4. Locate the loaded family under Project Browser > Families and save it as an independent RFA, or use Edit and Save As > Family.
5. Preserve it in `01-original-families/` and prepare controlled copies in `02-controlled-test-families/`.
6. Inspect the saved family independently for compatibility, category, type inventory and dimensions.

Type catalogs select configurations during loading; the catalog choices initially proposed are not proof of which types were actually saved. The cabinet is a possible project 07 seed, subject to verifying editable type dimensions and geometry regeneration.

## Type, instance, formulas and lookup tables

A type parameter is configured per family type; an instance parameter can vary between placed elements. The fixture standard requires a Type parameter. The elbow deliberately uses Instance scope to test rejection. Keep its single Standard type; no extra types are required for this case.

The elbow's dimensional defaults, formulas and lookup tables illustrate behavior beyond a list of type sizes. Do not interpret an instance default in a family file as the value of every placed instance. Formula-driven values are not evidence of direct editability. This preparation does not modify formulas, lookup tables, connectors or geometry.

## Language compatibility

During door acquisition, English catalog parameter names produced warnings in Spanish Revit. The user subsequently changed Revit to English. Localization mismatch was the working explanation; a successful reload and all dimensional values still need independent confirmation.

Use stable API identifiers for built-in parameters and category identity, and GUIDs for shared parameters. Visible translated labels should not determine identity. The configuration's English Text and Identity Data labels are semantic requirements; the future reader must normalize API metadata without relying on UI language.

## Shared parameter definitions

| Property | Canonical definition | Conflict definition |
|---|---|---|
| File | `config/shared_parameters.txt` | `config/shared_parameters_conflict.txt` |
| GUID | `f19af914-3a22-451e-b58d-4f82c4903b87` | `2a34579b-a651-42e1-ba25-6deb7bf530f6` |
| Definition group | Portfolio_Standards | Portfolio_Standards |
| Name / data type | Portfolio_ContentCode / TEXT | Portfolio_ContentCode / TEXT |
| Visible / user modifiable / hide when no value | 1 / 1 / 0 | 1 / 1 / 0 |

Both definitions retain UTF-16 LE with BOM, tabs, headers and line endings. Replacing the conflict GUID with the canonical GUID reconstructs the original bytes exactly. Both GUIDs are valid, distinct UUID v4 values. Neither definition was changed during this M00 update. See [validation evidence](VALIDATION_LOG.md) for hashes.

The definition group organizes the TXT file. **Type** scope and the **Identity Data** family UI group are assigned when adding the parameter to a family. Every type must contain nonblank text after trimming whitespace. Revit's definition file does not automatically enforce required values.

[family_standards.json](../config/family_standards.json) defines Residential BIM Content Standard v1.0. Its structure and rule semantics are described in [configuration contract](CONFIGURATION.md). It applies to all selected input families without category restrictions. The configuration is defined; its loader and evaluator are not implemented.

## Controlled expected results

| Fixture | Expected finding | Expected status |
|---|---|---|
| Door | NONE | PASS |
| Window | MISSING_PARAMETER | FAIL |
| Cabinet | EMPTY_VALUE | FAIL |
| Elbow | WRONG_PARAMETER_SCOPE | FAIL |
| Timber | GUID_MISMATCH | FAIL |
| Intentional invalid text file | FILE_OPEN_ERROR | ERROR |

[tests/expected_results.csv](../tests/expected_results.csv) is the authoritative six-case matrix. Expected outcomes do not assert that the auditor ran. Actual statuses are NOT_RUN; unavailable counts, values and affected types are explicitly PENDING_LOCAL_VERIFICATION. These deliberate conditions are not claims of defects in Autodesk content.

The invalid fixture is a 166-byte UTF-8 text file at `sample-models/03-edge-cases/invalid-family.rfa`, containing an explicit intentional-invalid message. It was created independently; no valid family was corrupted.

## Manifest, inventory and preservation

[tests/fixture_manifest.csv](../tests/fixture_manifest.csv) records eleven selected fixtures: five originals, five controlled copies and the invalid file. Each has its actual size and SHA-256, with project-relative paths. Category labels are reported context, explicitly pending API verification. Original rows are BASELINE_ONLY and are not expected to pass the synthetic standard.

All eleven were readable after the user closed working documents. All five originals match [the initial baseline](../examples/family_selection.json). Four controlled copies differ from their originals; the window is byte-identical to its original, consistent with an intentionally absent parameter but not proof of absence. Hashes identify bytes, not Revit parameter validity. Recalculate after any future save.

[tests/fixture_inventory.csv](../tests/fixture_inventory.csv) identifies six numbered Revit backups in the controlled folder: cabinet .0001, door .0001 and .0002, elbow .0001, and Timber .0001 and .0002. They remain untouched and excluded from the selected fixtures. No additional temporary, journal, cache or unexpected files were found under sample-models during this inspection. No originals, controlled families or backups were renamed, overwritten or deleted.

The initial examples baseline is historical evidence, including the earlier door lock. [examples/expected_results.csv](../examples/expected_results.csv) is now a pointer to the authoritative test matrix, preventing two conflicting copies of expectations.

## Screenshots and evidence limits

- [06 — Door content code](../screenshots/06-compliant-door-content-code.png): Identity Data shows Portfolio_ContentCode = DOOR-INT-2480 for the visible 24-inch by 80-inch type. It does not establish every type's value or the shared GUID.
- [07 — Window missing parameter](../screenshots/07-window-missing-parameter.png): the visible parameter list has no Portfolio_ContentCode entry; full API absence still needs confirmation.
- [08 — Cabinet empty value](../screenshots/08-cabinet-empty-parameter.png): Portfolio_ContentCode is visible and blank for the visible 36-inch type; GUID and all types remain unverified.
- [09 — Elbow scope](../screenshots/09-elbow-incorrect-parameter-binding.png): Shared parameter, Text, Identity Data and Instance are selected. The screenshot alone does not prove the final saved state or GUID.

Timber GUID evidence is still missing. Additional library/type-catalog/definition screenshots are useful but not fabricated. Evidence filenames do not constitute auditor PASS results.

## Source control and next steps

[Applied Git fixture tracking policy](GIT_FIXTURE_TRACKING_PROPOSAL.md) records the eleven exact RFA exceptions authorized for staged review. The technical plan and complete fixture package are prepared for Cloud; six backups, unrelated files, outputs and private context remain excluded. Original bytes are preserved. Commit requires final staged approval; pushing Autodesk-derived content additionally requires confirmation of repository privacy and content-use permissions.

Commit 01 is `43cf71b`; preparation-context documentation is `a8079ae`. Commit 02 remains pending approval. M00 technical preparation is finalized for staging, including [PLAN.md](../PLAN.md), [Cloud handoff](CODEX_CLOUD_HANDOFF.md), [repository readiness](REPOSITORY_READINESS.md) and [local integration instructions](../tests/REVIT_INTEGRATION.md). This does not certify saved-family metadata or implement M01.

Before implementation acceptance:

1. Verify exact Revit release/build and active pyRevit engine.
2. Independently inspect all saved categories, actual type names/counts and parameter metadata, including shared GUID, Text type, scope and Identity Data.
3. Confirm all door type values, at least one blank cabinet value, window absence, elbow Instance scope and Timber conflict GUID. Record exact expected targets and evidence.
4. Load both definition files manually in Revit and confirm compatibility. Restore the canonical definition selection after preparing the conflict case.
5. Confirm file compatibility without unintended upgrade and retain unchanged original hashes. Record any save and refresh the manifest.
6. Review the complete staged fixture package and obtain commit approval. Confirm repository privacy and content-use permissions before any push of Autodesk-derived content.
7. Implement discovery and configuration validation in M01, then document lifecycle, inventory, rule evaluation, reporting and actual Revit acceptance.
