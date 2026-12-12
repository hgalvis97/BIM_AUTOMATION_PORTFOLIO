# Test Environment & BIM Standards

## Purpose and evidence

Prepare a reproducible multidisciplinary residential content library before implementing the Family Library Auditor. This document reconciles the earlier preparation discussion with the files now present in the repository. It records technical decisions only.

Evidence levels are explicit: local files and original hashes were inspected; acquisition history and family characteristics below were reported during preparation; the supplied latest door screenshot was visually reviewed. These do not constitute automated Revit acceptance or independent inspection of every saved RFA.

## Environment and language

Target: Windows, Revit 2024.3, English UI, pyRevit 7.1, IronPython, VS Code and Git/GitHub. See [ENVIRONMENT.md](ENVIRONMENT.md) for actual installation checks and remaining release/engine verification.

The door type catalog produced warnings about English parameter names while Revit was running in Spanish. The user then reported switching Revit to English. The latest supplied Family Types / Parameter Properties screenshot also displays English UI. Language mismatch was the working explanation; resolution and dimensional correctness of every saved type still require verification.

Use stable API identities for built-in parameters and category keys, and GUIDs for shared parameters. Translated labels and type names are presentation data, not substitutes for identity. Do not derive measured dimensions from type names.

## Family acquisition and selection

Acquire only the required individual families; no full content library installation is needed for this workflow.

1. Open a practice project and select Insert > Load Autodesk Family.
2. Search for each selected family, using the appropriate English content region available in the service.
3. Choose the needed types when a catalog is offered.
4. Find the loaded family under Project Browser > Families and save it as an RFA, or use Edit and Save As > Family.
5. Preserve the saved original in `sample-models/01-original-families/`; make working copies in `sample-models/02-controlled-test-families/`.
6. Confirm the saved file's compatibility, category, actual types and dimensions independently before using it as ground truth.

| Local filename | Reported category | Discipline | Preparation observations |
|---|---|---|---|
| `Door-Interior-Single-Flush_Panel-Wood.rfa` | Doors | Architecture | Type catalog and dimensions; five 80-inch-high sizes were initially proposed, not confirmed as the saved inventory |
| `Window-Fixed.rfa` | Windows | Architecture | Six loaded types reported |
| `Base Cabinet-Double Door.rfa` | Casework | Architecture | Width, Height, Depth and material parameters reported |
| `Elbow - PVC - Sch 40.rfa` | Pipe Fittings | Mechanical / Plumbing | One Standard type, instance defaults, formulas and lookup tables reported; retain the single type |
| `Timber.rfa` | Structural Framing | Structure | Seven loaded types reported |

The latest door screenshot shows the current type label `34" x 84"`, which differs from the initially proposed 80-inch selection. Record the actual saved type list instead of assuming the earlier proposal was used. Original hashes remain in [family_selection.json](../examples/family_selection.json); reported characteristics do not overwrite that baseline.

The cabinet is a candidate for reuse in project 07. Its dimensions must be verified as editable type parameters that regenerate geometry before it can be accepted as a seed family. Project 06 must reuse the canonical shared GUID; retain the wrong-GUID case as a separate negative test rather than automatically replacing its definition.

## Shared parameter requirements

The existing `config/shared_parameters.txt` defines `Portfolio_ContentCode`, GUID `f19af914-3a22-451e-b58d-4f82c4903b87`, Text, definition group `Portfolio_Standards`, visible and user modifiable, with Hide When No Value disabled. Preserve that file and GUID.

When adding it to a family, choose **Type** and **Identity Data**. Each audited type must have a nonblank value. Required/nonblank are audit rules, not restrictions automatically imposed by the text definition. This is a synthetic portfolio standard, not an employer standard.

## Controlled cases and commit sequence

| Working family | Intended condition | Expected result | Preparation status |
|---|---|---|---|
| Door | Correct GUID, Text, Type, Identity Data, values on every type | PASS | IN PROGRESS; user editing |
| Window | Parameter absent | FAIL: missing parameter | PENDING |
| Base cabinet | Correct parameter, blank on at least one type | FAIL: empty value | PENDING |
| PVC elbow | Correct shared definition, Instance binding | FAIL: wrong binding | PENDING |
| Timber | Same name, different shared GUID | FAIL: GUID mismatch | PENDING |

The assignments describe deliberate fixtures, not defects attributed to Autodesk content. [expected_results.csv](../examples/expected_results.csv) stores planned outcomes separately from actual results, which remain NOT_RUN. Supplementary cases include an independent invalid file, non-applicable category and a document already open by the user.

- **Commit 01 — Environment & BIM Standards:** `43cf71b`; structure, selection, shared definition and initial documentation.
- **Documentation reconciliation:** this update; records the preparation context and corrected language/group requirements.
- **Commit 02 — Controlled Test Fixtures:** pending; record actual saved types, fixture hashes, independently inspected conditions and expected findings before developing the auditor.
- **M01–M06:** discovery/rules, document lifecycle, inventory, standards validation, reports, then Revit acceptance. Fixture preparation is M00 and does not complete these implementation milestones.

## Resumption checklist

1. Continue in `feature/05-family-library-auditor`, in the existing door working copy. Do not overwrite or forcibly close it.
2. The latest screenshot has Shared parameter and Type selected, but says `<No parameter selected>` and still groups under Dimensions. Select `Portfolio_ContentCode` from `Portfolio_Standards`, change the group to Identity Data, and verify Text before accepting.
3. Record the actual door type names and fill every type with a synthetic nonblank content code. The screenshot alone does not prove the parameter has been added or values saved.
4. Save only the working copy when ready; after the user closes it, record its hash and manual expected findings. Keep original hashes unchanged.
5. Prepare the other four agreed cases and record type-specific expected findings, then make Commit 02. Finish category keys and configurable rules before starting audit execution.

## Evidence to retain

Capture the five-file library, actual door types, cabinet parameters, elbow formulas/lookup tables and shared parameter definition. The localization warning is useful optional evidence. Screenshots must be sanitized before publishing. No screenshots have been copied into the public repository by this documentation update; the source image was reviewed in place.
