# Project 04 decisions

## 2026-11-29 — Establish M00 documentation

- Decision: use the supplied master guide unchanged at `MASTER_GUIDE.md`; preserve the shared v2.0 context as `SHARED_CONTEXT_SNAPSHOT.md`.
- Reason: retain the exact specification while separating historical context from current evidence.
- Consequence: implementation observations and pending checks live in the preflight and validation log; the supplied guide's initial status tables remain historical.
- Alternatives: reconstructing the guide from the referenced conversation was unnecessary once the original file became available.
- Authorization: current user request to create the fourth project folder, read the guide and initialize the project.

## 2026-11-29 — Prepare directories without executable placeholders

- Decision: create only initial project directories, documentation and `.gitkeep` files; create source modules by milestone.
- Reason: master guide section 5.1 calls for phase-specific files; no empty button should appear as implemented functionality.
- Consequence: no Project 04 extension is registered and no M01 code exists yet.

## 2026-11-29 — Preserve existing work and isolate the sample

- Decision: leave the root README and previous projects unchanged; copy the local Autodesk sample into the new ignored test-model directory.
- Reason: there is an existing user README edit; original sample and historical tools must be preserved.
- Consequence: no root README update or `.gitignore` change is needed during M00. Raw CSV exports must be kept outside tracked project content and reviewed before any future staging.
- Branch: current branch remains `main`; `feature/smart-qa-auditor` is the guide's proposed branch, pending explicit branch agreement. No Git history action is authorized by this setup.

## 2026-11-29 — User-selected button icon

- Decision: use the coffee-cup PNG supplied by the user for the Smart QA button.
- Asset: `../assets/icon.png`, preserved unchanged from `taza-de-tinto-negro.png`; copy integrity verified with SHA-256.
- Integration: copy the asset into `Smart QA.pushbutton/icon.png` when the M01 bundle is created. Button appearance at ribbon size remains untested.
- Authorization: explicit user choice of this image as the button icon; this does not approve the M00 gate or start M01.

## 2026-11-29 — M00 approved; implement M01

- Authorization: user explicitly confirmed previous buttons are present, requested branch creation and approved starting M01.
- Branch: created `feature/smart-qa-auditor` from current `main` at `8fb8806`; no commit, push or merge. The initial sandbox denied the Git ref write; the authorized scoped retry succeeded.
- Scope: category discovery and selection only; no M02 engine or M03 export. The support column says `Planned: M02` to avoid implying existing rule coverage.
- Architecture: `lib/smartqa/` inside the unique extension, no manual global path changes and no retained live document state. The package import is part of DISC-01.
- Inventory: one host collector pass using native non-type and view-independent filters; exclude non-model/invalid categories and explicit link/import, group/assembly container and known internal/datum classes. Accessible group contents remain eligible; no geometry prerequisite or phase/design-option filter. Validate the exclusion list against actual Revit inventory in DISC-04.
- Failure policy: incomplete discovery shows partial counts and diagnostic samples, then disables selection; cancellation stops without a normal discovery result. This is stricter than accepting an uncertain selection scope.
- Verification: installed IronPython 2.7.12 assemblies compile source and run behavioral fixtures without dependency installation. DB/UI doubles do not establish Revit integration.
- Icon: copied the unchanged user-supplied asset into the button bundle. Ribbon contrast and appearance require DISC-01 validation.
- Reference: Autodesk Revit 2024 Developer Guide, Applying Filters: https://help.autodesk.com/cloudhelp/2024/ENU/Revit-API/files/Revit_API_Developers_Guide/Basic_Interaction_with_Revit_Elements/Filtering/Revit_API_Revit_API_Developers_Guide_Basic_Interaction_with_Revit_Elements_Filtering_Applying_Filters_html.html . pyRevit forms/output signatures were inspected in the installed 7.1 source rather than inferred from newer online documentation.

## 2026-11-29 — Clarify inventory coverage and implement M02

- User asked whether discovery was limited to Doors/Windows. Clarified: inventory covers eligible model categories; audit support is category-specific. Preserve the master guide's Doors/Windows MVP and record additional rule packs as post-MVP work. No generic Mark/dimension rules will silently be applied to Walls or other categories.
- User supplied real M01 selection/output screenshots and explicitly requested the next phase and a Git commit. This authorizes M02 and a local implementation/documentation commit. Pending manual criteria remain pending; it is not a claim that all M01 tests passed, nor approval of M02/M03 or push/merge.
- Saved the selection screenshot unchanged as `screenshots/03-multi-category-selection.png`. The output screenshot includes a machine/account label, so it remains chat-only evidence. Sanitized the personal absolute checkout path in the historical context snapshot; original downloaded context remains unchanged. Master guide remains an exact copy.
- M02 extraction uses built-in Mark, category-specific DOOR/WINDOW Width/Height, GetDataType/SpecTypeId.Length and UnitUtils. Signatures and names checked against installed Revit 2024 API XML. Test fixtures now use actual observed built-in category IDs; production always resolves built-in enum identity.
- Added pure rule registry and engine, type-data cache, explicit read states, category duplicate completeness, per-rule exception isolation and reconciled coverage counters. Non-finite dimensions become READ_ERROR; absent/empty type values alone permit fallback.
- M02 output is intentionally an interim values/findings table for controlled validation; full report/navigation and safe CSV remain M03. It shows explicit execution/coverage states and preview limits.
- Commit scope: only Project 04 files, retaining the unrelated root README modification. Describe implementation and actual local tests; do not present M02 as Revit-verified.
