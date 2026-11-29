# BIM Automation Portfolio — Shared Project Context

**Version:** 2.0  
**Updated:** November 24, 2026  
**Purpose:** Shared reference for a multi-chat ChatGPT Project. Each conversation covers one BIM automation tool, while this document preserves common decisions, learning objectives and project boundaries.

## 1. Portfolio mission

Build a practical, publicly documented portfolio of small Autodesk Revit automation tools that demonstrate Python, pyRevit, Revit API, BIM data handling, validation and safe model modification. Target roles include BIM Automation, VDC, Digital Construction and AEC technology roles in Canada.

**Repository:** https://github.com/hgalvis97/BIM_AUTOMATION_PORTFOLIO

**Working approach:** Build → Test → Commit → Document → Learn. Prioritize runnable milestones, sample-model tests, complete scripts, traceable commits, and portfolio-grade documentation. Review Python and Revit API concepts after functional milestones, with deeper explanations on request.

## 2. Development environment

- Operating system: Windows.
- Autodesk Revit: 2024.3 (Spanish-language interface).
- pyRevit: 7.1.0.26319, using IronPython for the scripts in Project 1.
- Editor: Visual Studio Code.
- Source control: Git, GitHub. Branch `main` holds published Projects 01 and 02. Project 01 used `refactor/qa-checker`; Project 02 used `feature/batch-parameter-editor`, merged into `main`.
- Local workspace at the time of Project 1: `<local checkout>/BIM_AUTOMATION_PORTFOLIO` (personal absolute path sanitized in this repository snapshot; verify on the current computer).
- pyRevit custom extension roots: Project 01 `01-bim-model-qa/src/`; Project 02 `02-batch-parameter-editor/src/`.
- Extensions have distinct root names (`VDCTools.extension`, `BatchParameterTools.extension`) but share the `VDC.tab` interface.
- Sample model: Autodesk `racbasicsampleproject.rvt`, kept locally and excluded from Git. Project 02 uses a separate local copy `02-batch-parameter-editor/sample-models/batch-editor-test.rvt`.
- `.gitignore` excludes Revit models and temporary/local files. Confirm sensitive material and screenshots before publishing.

## 3. Portfolio roadmap and dedicated chats

| Chat | Folder | Goal | State |
| --- | --- | --- | --- |
| Project 01 — BIM Model QA Checker | `01-bim-model-qa/` | Read model data and flag QA issues | Functional prototype, published |
| Project 02 — Batch Parameter Editor | `02-batch-parameter-editor/` | Safely modify selected Revit instance text parameters in batches | Functional prototype, published on `main`; advanced validation pending |
| Project 03 — BIM Quantity Extractor | `03-bim-quantity-extractor/` | Extract, group and export quantities for analysis | Next project — not yet implemented |

A dedicated conversation is the working log for each project. Shared decisions belong in this file; detailed code and results live in GitHub and the relevant project's README. Do **not** assume another chat's full transcript is accessible in a new conversation.

## 4. Project 01 — Completed context

**Name:** BIM Model QA Checker  
**Source path:** `01-bim-model-qa/src/VDCTools.extension/VDC.tab/Quality Control.panel/Model QA.pushbutton/script.py`  
**Documentation:** `01-bim-model-qa/README.md`  
**Screenshots:** `01-bim-model-qa/screenshots/`

### Implemented architecture

1. `collect_doors(document)` — `FilteredElementCollector` over `OST_Doors`, excluding type definitions.
2. `get_string_parameter(element, parameter_id)` — safeguards against nonexistent/empty/wrong-storage parameters.
3. `get_dimension_mm(element, parameter_id)` — reads Revit `Double` length and converts internal feet to millimeters using `UnitUtils`.
4. `extract_door_data(door, document)` — creates structured dictionaries with element ID, type ID, Mark, type name, width and height; checks type parameters first, with instance fallback for dimensions.
5. `validate_doors(all_door_data)` — returns structured QA findings.
6. `format_dimension`, `get_severity_counts`, `generate_report`, `main` — format and display a pyRevit HTML/Markdown report with linked Revit elements.

### Validation rules

- **Missing Mark — ERROR:** Mark is null, empty or whitespace.
- **Duplicate Mark — WARNING:** same normalized Mark across multiple instances; project-specific uniqueness requirements may vary.
- **Missing Dimensions — REVIEW:** width or height not retrievable from the queried parameters, not proof of defective geometry.
- **Invalid Dimensions — ERROR:** zero or negative width/height.

### Observed test results

- Autodesk architectural sample: **16** door instances, **5** available types and **5** used types.
- Controlled model tests verified Missing Mark detection and Duplicate Mark detection (two doors sharing Mark `206A`).
- Report includes inventory, counts by severity, findings, and `output.linkify()` element navigation.
- Script is read-only; it does not create Transactions or change the Revit model.
- Missing/invalid dimension validation has not received complete controlled testing; do not claim full coverage.

### Technical lessons

- Difference between Revit categories, families, types and instances.
- `door.GetTypeId()` returns an `ElementId`; `doc.GetElement(type_id)` gets the type object.
- IronPython access to `door_type.Name` caused `AttributeError`; `SYMBOL_NAME_PARAM` was used instead.
- `DB.StorageType.String`, `.Double` and `AsString()`/`AsDouble()` matter.
- Git commits, refactoring and removing duplicate `main()` execution; custom pyRevit button structure and icon.

### Documentation status

Project 01 remains published on `main`; its code, README and screenshots are preserved. A historical screenshot naming issue (`01-first-button-test.png.png`) was noted, but is not a blocker. Recheck live GitHub if the file inventory matters.

## 5. Project 02 — Completed development and handoff

**Name:** Batch Parameter Editor  
**Status:** Functional prototype, published on `main`; partial test coverage  
**Development branch:** `feature/batch-parameter-editor` (merged into `main`)  
**Verified merge reference:** `dc5d00b0f961aa804adaf94a3de3461707418965` (both branch tips identical when checked on November 24, 2026)  
**Main script:** `02-batch-parameter-editor/src/BatchParameterTools.extension/VDC.tab/Parameter Tools.panel/Batch Editor.pushbutton/script.py`  
**Rollback test:** `02-batch-parameter-editor/src/BatchParameterTools.extension/VDC.tab/Parameter Tools.panel/Rollback Test.pushbutton/script.py`  
**Documentation:** `02-batch-parameter-editor/README.md`  
**Screenshots:** `02-batch-parameter-editor/screenshots/`  
**Local test model:** `02-batch-parameter-editor/sample-models/batch-editor-test.rvt` (not tracked by Git)

### Goal and scope

Allow the user to select Revit element instances and safely modify supported **instance text parameters** using pyRevit, with prevalidation, confirmation, a single transaction, and explicit result reporting. Unlike Project 01, this tool writes to the model. The project is a portfolio prototype, **not production-certified**.

### Implemented milestones

1. **Milestone 01 — Basic Editor:** Select elements; edit built-in `Comments` in a batch; validate presence, storage type and writability; preview; confirm; commit and report results.
2. **Milestone 02 — Controlled Rollback Test:** Independent pyRevit button simulating an exception after a temporary text update, then attempting `Transaction.RollBack()` and comparing the restored value.
3. **Milestone 03 — Enhanced Selection:** User-selectable built-in `Comments`, single-element `Mark`, and manually named custom instance text parameters (the latter was superseded in the next milestone).
4. **Milestone 04 — Automatic Discovery:** Inspect `Element.Parameters`, filter writable `DB.StorageType.String` parameters, resolve supported positive-ID `DB.ParameterElement` definitions and intersect compatible parameter identities across eligible instances. Build options automatically through pyRevit UI. Continue to handle `Comments` and `Mark` explicitly.

### Final tool architecture

- `get_selected_elements(document, uidocument)` obtains current selection through `Selection.GetElementIds()` and `Document.GetElement()`.
- `is_supported_instance(element)` excludes element types and grouped elements.
- `get_discoverable_parameters(element, document)` inspects candidate instance parameters and document-level definitions.
- `discover_common_parameters(elements, document)` intersects candidate parameter IDs across eligible selected instances.
- `builtin_is_editable(element, builtin_id)` checks dedicated built-in parameters.
- `choose_parameter(elements, document)` creates the pyRevit selection menu, showing `Comments` in batch and `Mark` only for one selected instance.
- `get_target_parameter(element, config)` and `validate_element(element, config, new_value)` resolve the target parameter by identity and reject unsupported, readonly, mismatched, or already-matching values.
- `prepare_batch(elements, config, new_value)` separates editable from skipped elements and records previous text values.
- `print_preview(...)` displays planned changes before user confirmation.
- `apply_batch(document, editable, new_value)` uses one `DB.Transaction`, `Parameter.Set()`, `Commit()`, and guarded rollback/status handling.
- `print_results(...)` reports committed, rolled-back or unverified outcome, updated count, skipped count and errors.
- `main()` coordinates the workflow; one execution entrypoint.

### Verification evidence — do not overstate

**Observed in Revit:**

- Milestone 01 updated **3 door instances**, assigned built-in `Comments = QA TEST`, skipped **0**, and reported `TransactionStatus.Committed`; the value was observed in Revit Properties.
- Milestone 03 parameter-selection interface was opened and exercised locally, as reported by the user; no full per-option testing log was preserved.
- Milestone 04 automatic selection window opened with **2 selected doors**, showing `Comments [Built-in | Batch]`. This is consistent with single-element `Mark` restriction. This alone does **not** verify a custom-parameter write or prove the full discovery logic for every parameter configuration.

**Implemented but not fully evidenced:**

- Controlled rollback test button was created; an explicit recorded `PASS` plus restored value was not preserved in this chat/README.
- Automatic editing of newly discovered custom parameters was **not** tested end-to-end.
- `Mark` model-wide uniqueness checks are not implemented; the interface restricts it to one instance.
- Group, readonly, missing-parameter, cancel, failure and worksharing edge cases do not have full controlled test coverage.
- No production-use or linked-model compatibility claim is warranted.

### Key Revit API concepts

`UIDocument`, `Document`, `Selection`, `ElementId`, `Element`, `ElementType`, `Parameter`, `ParameterElement`, `BuiltInParameter`, `StorageType`, `Parameter.IsReadOnly`, `Parameter.AsString()`, `Parameter.Set()`, `Element.Parameters`, `get_Parameter(BuiltInParameter)`, `DB.Transaction.Start()`, `.Commit()`, `.RollBack()` and `TransactionStatus`.

### Design decisions and constraints

- Keep separate extension root `BatchParameterTools.extension` to avoid collisions with Project 01's extension; both can share `VDC.tab`.
- Modify only the current selection and explicitly supported **instance** text parameters, never types.
- Skip grouped elements and candidates with missing, incompatible, readonly or unchanged parameters.
- Use stable IDs for supported document-defined discovered parameters instead of blindly matching display names.
- Only list discovered parameters common to all eligible selected instances.
- Exclude most built-in parameters from discovery; allow `Comments` for batch edits and `Mark` only for single-instance edits.
- Reject empty replacement text; no unit-bearing numeric or `ElementId` writes.
- Use one atomic transaction for eligible changes; do not claim rollback is fully validated without controlled test evidence.
- Store `.rvt` sample models locally; publish scripts, README and appropriate screenshots in Git.

### Publication and follow-up

- Project 02 code and README are published on `main` in the shared repository.
- `main` and `feature/batch-parameter-editor` matched at commit `dc5d00b` when checked on November 24, 2026.
- The root portfolio README was previously stale (`Project 02 — Planned`); a documentation update to mark it as a published functional prototype was prepared. Verify the most recent root README before claiming its updated state.
- The rollback test button is retained as an experimental tool, not evidence of a fully validated rollback implementation.
- Future improvements: more testing, worksharing, uniqueness checks, optional GUID identification, numeric parameters with units, CSV-driven updates.

## 6. Project 03 — Starter brief and dependency handoff

**Name:** BIM Quantity Extractor  
**Planned folder:** `03-bim-quantity-extractor/`  
**State:** Not yet implemented. Start in a **new dedicated chat**.

### Goal

Create a **read-only** pyRevit tool to extract quantities and identifying BIM data from the active Revit model, group them meaningfully, and export structured output that can be analyzed in Excel or Power BI.

### Proposed MVP (to confirm at kickoff)

1. Select one clearly scoped element category or small predefined set; avoid generic all-model extraction initially.
2. Collect instances through `FilteredElementCollector` and exclude element types.
3. Read built-in quantities and identity parameters, distinguishing instance and type properties.
4. Convert internal values using Revit 2024 `UnitUtils` and `UnitTypeId` where necessary; document missing or invalid quantity parameters.
5. Group by category, family and type, with clear quantity semantics and no double counting.
6. Display a readable pyRevit report with counts and totals.
7. Export a CSV with stable headers, unit labels and unambiguous numeric values for downstream data analysis.
8. Validate against a local copy of an Autodesk sample model; capture screenshots and known expected totals.
9. Publish milestone commits and a project-specific README.

### Transfer from earlier projects

- **Project 01:** Reuse the *concepts*, not necessarily the source: `FilteredElementCollector`, type-vs-instance logic, `StorageType`, `AsDouble()`, `UnitUtils`, null handling, structured dictionaries, reporting and QA.
- **Project 02:** Reuse input-validation, confirmation, user-selection, reporting and Git workflow concepts. **Do not use `Transaction` or `Parameter.Set()` for read-only quantity extraction.**
- Use a unique extension name, e.g. `QuantityTools.extension`, with the shared `VDC.tab` if appropriate; do not register multiple roots using the same extension name.
- Keep models out of Git and treat tested functionality separately from implemented functionality.

### Definition of done

At least one category produces a validated report and CSV on a sample model. Include field definitions, units, grouping logic, counts, screenshots, exact test outcomes, clear limitations, README and coherent commits before merging to `main`.

## 7. Teaching preferences and working rules

- Explain in Spanish; use English for source code comments, UI labels, READMEs and portfolio descriptions.
- Favor complete copy/paste-safe blocks at feature milestones to avoid partial-script indentation and duplicate-entrypoint mistakes.
- Keep one `main()` and one `if __name__ == "__main__": main()` in the final script.
- Prioritize building and testing functional milestones; explain what was implemented briefly, then review Python and Revit API internals in a later learning pass or when asked.
- Save screenshots with incremental filenames and create Git commits after a functional/tested milestone.
- Differentiate *verified in Revit* from *implemented but not validated*.
- Use the exact installed Revit/pyRevit version; do not assume every Python package is available to IronPython.
- Do not automatically edit, upload or merge repository code unless the user explicitly requests that action. Review actual repo state before asserting a Git milestone is complete.
- Prefer a reproducible MVP before extra features.

## 8. Knowledge preservation protocol

At the end of each project chat:

1. Update that project's `README.md` in the repository with implemented capabilities, evidence and limitations.
2. Commit/push its code and screenshots.
3. Add a short **Project Handoff** entry to this shared context: project status, branch, exact key paths, major API concepts, tested behaviors, unresolved issues and next project dependencies.
4. Upload the updated context file to the ChatGPT Project sources or replace the old source.
5. In a new chat, explicitly reference this shared document and the relevant GitHub path; ask the assistant to verify current repository state when needed.

Do not rely only on implicit conversational memory. This document is an orientation source; GitHub is the source of truth for code, and actual Revit runs are the source of truth for functionality.

## 9. Suggested Project-level instructions for ChatGPT

You are my technical tutor and development partner for a 3-project BIM Automation Portfolio. Use the Project source `BIM_AUTOMATION_PROJECT_CONTEXT.md` as shared context, and GitHub `https://github.com/hgalvis97/BIM_AUTOMATION_PORTFOLIO` as the canonical code reference. Each chat corresponds to one project; keep its scope unless I ask to switch. Teach in Spanish, but write code, code comments, READMEs and Revit button labels in English. My environment is Revit 2024.3, pyRevit 7.1 with IronPython, Windows and VS Code. Prioritize working, testable MVPs, complete runnable code, concise design explanations, later code review and good Git hygiene. Distinguish implemented functionality from verified functionality. Explain the safety of all Revit write operations, use Transactions and sample-model copies, and never assume that a commit or test happened without confirmation. Maintain continuity by updating concise handoffs and documentation at the end of each chat.

## 10. Starter message for Chat 3

**Title:** Project 03 — BIM Quantity Extractor (pyRevit + Revit API + CSV)

We are starting Project 03 of the BIM Automation Portfolio. Use the latest `BIM_AUTOMATION_PROJECT_CONTEXT.md` and inspect `https://github.com/hgalvis97/BIM_AUTOMATION_PORTFOLIO` as the source of truth. Projects 01 (read-only QA) and 02 (instance parameter editing with transactions) are published as functional prototypes. Project 02 core Comments write was tested, but advanced rollback and automatic custom-parameter write scenarios have incomplete evidence. Build a scoped, **read-only** quantity extractor for Revit 2024.3, pyRevit 7.1 and IronPython. Work with complete scripts, local Autodesk sample models, meaningful Git commits, tested CSV exports and clear README documentation. Follow Build → Test → Commit → Document → Learn; explain in Spanish, write code, UI and documentation in English. Start with an MVP for one suitable model category and define quantity units, grouping and validation before implementation.

## 11. References

- GitHub portfolio: https://github.com/hgalvis97/BIM_AUTOMATION_PORTFOLIO
- Autodesk Revit API 2024: https://www.revitapidocs.com/2024/
- pyRevit documentation: https://docs.pyrevitlabs.io/
- pyRevit source: https://github.com/pyrevitlabs/pyRevit
