# Validation log

## Commit 01 — Environment & BIM Standards

Date: 2026-12-11 (America/New_York).

- IMPLEMENTED: project structure, documented family selection, preserved shared parameter definition, draft machine-readable standard and environment documentation.
- STATIC_CHECKED: JSON parsing, shared GUID/name/Text consistency, original file hashes, Git ignore rules and staged diff review (see the commit for the exact file set).
- PURE_TESTED: NOT APPLICABLE; no auditor logic implemented.
- REVIT_TESTED: NOT RUN.
- PUBLISHED: NOT REQUESTED; local commit only.

Evidence: five original RFA files were readable and SHA-256 hashed. Four working copies matched their originals at inspection. The controlled door was locked by another process and its hash is explicitly unknown. No files were closed, changed or replaced to bypass the lock. Family provenance, release compatibility, categories, types and parameter contents have not been inspected in Revit.

`pyrevit env` reported clone version `7.1.0.26319+1907`, then failed during attachment inspection due to registry access restrictions. Exact Revit update, active pyRevit attachment and engine remain unverified.

The draft standard deliberately has no active category rules. Complete manual category inspection before implementing and freezing the M01 rules contract. This environment commit does not complete the planned discovery milestone.

## Preparation context reconciliation — 2026-12-11

Reviewed the related preparation discussion and latest supplied door screenshot. Added the individual Autodesk acquisition workflow, reported multidisciplinary content observations, English UI change, Identity Data requirement, family-specific fixture assignments and Commit 02 checklist. No private roadmap, personal feedback or conversation transcript was copied into public documentation.

Evidence correction: English UI is visible in the supplied screenshot and the user had reported changing language. The controlled door lock is expected because the user is editing it. Its screenshot shows Shared parameter / Type selected, no definition selected yet, and Dimensions still selected as the group. Parameter insertion, values, save state and saved type inventory remain unverified. The current type label is `34" x 84"`, so earlier proposed sizes are not treated as ground truth.

Remote access correction: successful pushes published `43cf71b` and integration commit `eff18a9`; both `main` and the project branch were verified at `eff18a9` before this documentation update.

STATIC_CHECKED: draft JSON parses; parameter name/GUID/Text and definition flags match the existing TXT; five expected fixture rows reference existing working files; outcomes are PASS/FAIL expectations with actual_result NOT_RUN; local Markdown links resolve; staged diff has no whitespace errors. REVIT_TESTED remains NOT RUN for independent saved-file inspection and auditor acceptance. Reported window/timber counts and family characteristics remain preparation observations, not automated results.

## M00 test data preparation snapshot — 2026-12-11

Prepared the named Residential BIM Content Standard v1.0, configuration contract, six-case expected-results matrix, eleven-file hash manifest, complete sample inventory and exact project-only Git ignore proposal. Created only the independently invalid 166-byte text fixture; existing RFA families and backups were not modified. No auditor code, ignore edits, staging, commit or push was performed.

After the user closed the working documents, all eleven selected fixtures were hashed successfully. The five originals match the initial baseline. Four controlled families differ; the window remains byte-identical to its source. Six numbered backups were found and preserved. No selected files are missing. Three earlier read locks are resolved for this snapshot.

Definition verification: UTF-16 LE BOM, tabs, header/group/property consistency, valid distinct UUID v4 identifiers and byte-for-byte equivalence after reversing only the conflict GUID. Both files are unchanged:

- Canonical SHA-256: `0a76b4f5b506c88cfb8339809ec5ca69fad49fdbbfc6dfb4edf4b3895c001abf`.
- Conflict SHA-256: `0602fda19da6a9447c48dddcd113760993b4450e3478d463daab582bd7c68036`.

Preparation screenshots 06–09 were supplied by the user and saved locally. They support the visible door value, absent window entry, empty cabinet value and selected elbow Instance scope. They do not establish all saved types, GUIDs or completed auditor results. Timber GUID evidence is missing. All six actual audit statuses remain NOT_RUN. API metadata, Revit file compatibility and complete fixture correctness remain pending independent local verification.

STATIC_CHECKED: JSON structure and seven configured checks; six expected cases and eleven unique manifest paths/IDs; actual sizes and hashes; original baseline preservation; local documentation links; unchanged shared definitions and ignore files; no staged changes. No test claims are based solely on expected outcomes.

Git proposal validation: isolated temporary working-tree check allowed eleven selected paths and excluded twelve negative paths (six actual backups plus six unrelated/temp/journal/cache/output paths). Temporary files were removed; actual ignore configuration remained unchanged. `git diff --check` passed after documentation whitespace cleanup.

## M00 finalization for staged review

The user authorized staging all eleven selected fixtures and applying exact tracking exceptions. The sanitized PLAN.md, Cloud handoff, local integration procedure, screenshot evidence index and repository-readiness document were finalized. Project ignores now track the technical plan and eleven fixture paths while retaining six backup exclusions and private-context protection. Root private-instruction ignore changes were preserved and supplemented without removing unrelated global rules. No unrelated project files were modified.

This supersedes earlier proposal-only/staging-prohibited notes for tracking purposes. Commit and push remain explicitly unapproved. Before pushing Autodesk content, actual repository privacy and applicable content-use permissions must be confirmed. No current repository visibility assertion establishes those permissions.

The eleven manifest hashes and sizes were rechecked, and five originals still match the initial baseline. Canonical and conflict shared definition bytes remain unchanged. Available screenshots 06–09 document visible preparation only; Timber GUID evidence is pending. All actual Revit integration results remain NOT_RUN. No auditor code was added. Exact staged paths and total bytes are reviewed through the Git index before final approval is requested.

Index review detected automatic EOL normalization of the intentionally invalid text RFA (166 working bytes versus 164 staged bytes). Added a project `.gitattributes` rule disabling text conversion for all sample-model RFA paths, without editing any fixture. Restaged with that rule and verified raw blob identities and sizes for all eleven fixtures, so the Cloud checkout can reproduce manifest hashes exactly.

## M01 — configuration validation and family discovery

Date: 2026-12-11 (America/New_York). Implementation base: 444fab3. Working branch: feature/05-family-library-auditor. No commit or push performed for M01.

IMPLEMENTED: one pyRevit button; JSON selection before folder selection; strict schema 1.0.0 loader; deterministic nonrecursive discovery; four-digit backup exclusion; case-insensitive .rfa matching; directory/symlink exclusion; explicit case-only collisions; controlled folder errors; quiet cancellation; escaped local output with counts and names. No Autodesk document API imports, document opening, Transactions, saves, parameter reading/evaluation or exports exist in M01.

PURE_TESTED: 17 tests passed using bundled CPython 3.12.14:

```powershell
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' -B -m unittest discover -s 05-family-library-auditor/tests -p test_m01.py -v
```

Result: Ran 17 tests; OK. Includes valid/alternate definition identity, malformed/BOM/duplicate-key/nonfinite JSON, unknown schema/fields, missing fields, strict boolean policies, empty/incomplete/duplicate/unsupported rules, invalid GUIDs, deterministic sorting, uppercase extensions, ignored backups/directories/links, case collisions, filesystem error handling, empty folder, both cancellation points and invalid configuration blocking downstream work. Test doubles are limited to pure filesystem/callback behavior, not simulated Revit integration.

Actual controlled-folder discovery: five candidates, six backups excluded. Edge-case folder: one invalid-family.rfa candidate; no content validity is claimed. All eleven fixture sizes and SHA-256 values still match the M00 manifest. Temporary synthetic test files were created and removed only under ignored outputs.

STATIC_CHECKED: five runtime sources compiled with the installed pyRevit IronPython 2.7.12.0 assembly:

```powershell
powershell.exe -NoProfile -File 05-family-library-auditor/tests/check_ironpython_syntax.ps1
```

The first restricted attempt could not start Windows PowerShell; the same command succeeded with approved execution outside that restriction. Compilation did not execute the sources, import pyRevit or confirm standard-library/runtime behavior inside Revit. Actual active Revit engine remains unverified.

REVIT_TESTED: NOT_RUN. Extension registration, reload, button visibility, dialog behavior, counts in live output and cancellation need local acceptance using tests/M01_MANUAL.md. The installed forms.pick_file/pick_folder signatures and extension-path CLI syntax were inspected without changing pyRevit registration. The invalid RFA must remain a discovery candidate until M02. No parameter fixture acceptance results were changed.

Export v1.0.0 header/key/enum conventions were documented for later M05; no report implementation or fabricated audit output was added. M02 remains outside this change.

## M01 local evidence 01 — controlled family discovery

User-supplied screenshot: [10-m01-controlled-family-discovery.png](../screenshots/10-m01-controlled-family-discovery.png). Recorded 2026-12-11 (America/New_York); uncommitted local M01 implementation based on 444fab3.

Observed: Revit title displays Autodesk Revit 2024.3, English UI, reference project. Family Library Auditor appears under VDC / Content Tools with the requested icon. The pyRevit output banner reads `7.1.0.26319+1907:2712:2024.3.30`. The result shows Residential BIM Content Standard (1.0), seven validated checks, five controlled RFA candidates and six excluded numbered backups, with the expected sorted names.

PASS for observed button loading and the controlled-folder discovery summary. This is partial M01 Revit evidence, not full milestone acceptance. Selection/cancellation/error paths, empty folder, invalid-fixture folder and independent before/after document/hash checks remain NOT_RUN locally. The output states no families were opened or audited; the screenshot does not independently prove API lifecycle behavior or validate any family parameter. No M02–M06 result is inferred.

## M01 local evidence 02 — edge-case filename discovery

Recorded 2026-12-11 (America/New_York). User supplied [11-m01-invalid-family-discovery.png](../screenshots/11-m01-invalid-family-discovery.png). Revit 2024.3 output shows Residential BIM Content Standard (1.0), seven validated checks, the selected 03-edge-cases folder, one RFA candidate named invalid-family.rfa and zero excluded backups.

PASS for observed nonrecursive edge-folder discovery. M01 intentionally lists the .rfa extension without inspecting its contents. No FILE_OPEN_ERROR, family validity or M02 document lifecycle result is claimed. Controlled-folder and edge-folder summaries now have local evidence. Empty-folder, cancellation and invalid-configuration UI cases remain NOT_RUN. A disposable empty outputs/m01-empty directory was prepared for the next manual check. No fixtures changed; no commit or push.

## M01 local evidence 03 — empty-folder discovery

Recorded 2026-12-11 (America/New_York). User supplied [12-m01-empty-folder-discovery.png](../screenshots/12-m01-empty-folder-discovery.png) and confirmed completion. The Revit output shows seven validated configuration checks, selected outputs/m01-empty, zero RFA candidates, zero excluded backups and the normal message "No RFA candidates found in this folder." No error is visible.

PASS for the observed empty-folder summary. Controlled-folder, edge-folder and empty-folder discovery now have local screenshot evidence. Both cancellation points and invalid-configuration UI behavior remain NOT_RUN. No document lifecycle, family metadata or full integration acceptance is inferred. No commit or push performed.

## M01 local evidence 04 — unsupported schema rejection and acceptance summary

Recorded 2026-12-12 (America/New_York). User supplied [13-m01-unsupported-schema-rejected.png](../screenshots/13-m01-unsupported-schema-rejected.png). The Revit 2024.3 alert reads "Unsupported schema_version; expected 1.0.0." under Family Library Auditor - Preflight failed. The disposable outputs/m01-invalid-standards.json sets schema_version to 2.0.0; the canonical configuration was not edited. PASS for observed live UI rejection. The screenshot alone does not establish dialog timing; the implemented preflight order and pure test establish that invalid configuration blocks folder selection/discovery.

The user previously confirmed both requested cancellation checks were completed successfully: cancel configuration selection, and select valid configuration then cancel folder selection. These two results are USER_REPORTED_PASS, with no screenshot or independent UI recording. They must remain distinguished from the screenshot-observed cases.

M01 local acceptance now covers observed controlled-folder discovery (5 candidates / 6 excluded backups), observed edge-folder discovery (1 / 0), observed empty-folder handling (0 / 0), observed unsupported-schema alert, and user-reported cancellation at both selection points. Combined with the 17 passing pure tests and IronPython syntax compilation, M01 implementation and its requested local acceptance are complete within that scope. Unsupported extra configuration variants/collision/failure paths have pure-test coverage only, not live UI evidence.

After these user runs, all eleven fixture sizes and SHA-256 values were rechecked against the M00 manifest and match. This confirms bytes at the current snapshot; it is not an independent recording of Revit's open-document set. No family metadata audit, document lifecycle or M02–M06 result is inferred. No commit, push or next-milestone implementation was performed.

## M01 publication and M02 implementation — 2026-12-12

The user authorized pushing M01 and beginning M02. Commit 6154a66569db18f353a8c0c2a0480b0fe76d41a1 was pushed to origin/feature/05-family-library-auditor. No merge or unrelated project change was made.

M02 IMPLEMENTED: a selectable M01/M02 workflow, dependency-injected lifecycle policy and Revit 2024 adapter. Before opening, enumerate user documents, compare canonical local paths, hash source bytes, extract/dispose BasicFileInfo, require the current host format/flags, recheck open-document state and verify bytes again. Unknown/failed version metadata never falls back to opening. It reports FILE_OPEN_ERROR with version_preflight phase, which does not itself prove corruption. Other readable versions are SKIPPED_INCOMPATIBLE.

Owned documents are validated with IsFamilyDocument; OwnerFamily name and FamilyCategory are read with stable BuiltInCategory identity and ElementId.Value. Only newly owned documents are closed in finally with explicit Close(False). Read/close errors are retained; uncertain ownership, failed closure, changed source or final hash failure stops further inspection. Already-open/returned protected objects are never closed by policy. Final document counts are diagnostic only, not proof of identity preservation. No Transactions, parameter reads/edits, saves, upgrades, CSV exports or standards evaluation were added.

API review: Revit 2024 references and installed RevitAPI.xml explicitly document BasicFileInfo.Extract for RFA, current/later version flags, in-memory OpenDocumentFile(String), Close(Boolean), family/category metadata and category BuiltInCategory. Installed pyRevit HOST_APP.app and CommandSwitchWindow signatures were inspected. This establishes the chosen documented route, not actual local API success. References and limitations are in M02_API_NOTES.md.

PURE_TESTED: CPython 3.12.14 ran 40 tests successfully (17 M01 regression + 23 M02 controlled-adapter checks):

```powershell
& 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe' -B -m unittest discover -s 05-family-library-auditor/tests -p 'test_m0*.py' -q
```

Checks cover current/old/new/unknown versions, no fallback on BasicFileInfo failure, already-open detection including the second snapshot, returned protected object, uncertain ownership, null/open/read/non-family errors, close false/exception, hash changes/failures, info disposal and explicit False argument, stable category key versus localized name, and unknown category REVIEW. The doubles do not establish real Autodesk behavior. All eleven actual fixture sizes/hashes still match the M00 manifest through the M01 regression check.

STATIC_CHECKED: seven runtime sources compiled with installed IronPython 2.7.12.0 via tests/check_ironpython_syntax.ps1. This is compilation only. M02 REVIT_TESTED: NOT_RUN, including known-current RFA preflight support, open/read/close, invalid-file result, user-document ownership and unchanged-source checks. Unsupported-release and forced close/read-error live fixtures/harnesses are not supplied. See tests/M02_MANUAL.md for independent acceptance.

M02 changes remain local and uncommitted; no M02 push or M03 implementation was performed. Temporary pure-test files were created/removed only under ignored outputs; existing RFA files and definitions were not modified.

## M02 local evidence 01 and empty-name correction — 2026-12-12

User supplied [14-m02-first-inspection-empty-family-name.png](../screenshots/14-m02-first-inspection-empty-family-name.png). Revit 2024.3 displays complete rows for cabinet, door, elbow and Timber: COMPLETED, file format 2024, CLOSED_WITHOUT_SAVE, UNCHANGED and no read/close exception. Observed keys are OST_Casework, OST_Doors, OST_PipeFitting and OST_StructuralFraming. The window section is clipped after its COMPLETED line; its complete metadata/close/hash result and final application document counts are not visible and are not inferred.

This provides partial real evidence of current-version BasicFileInfo preflight, open/read/category/close and reported source preservation for the visible rows. It also exposes a metadata presentation defect: Family is blank on those rows despite COMPLETED. Do not mark full M02 name acceptance PASS on this screenshot.

Review of Revit 2024 Document.Title documentation, installed RevitAPI.xml and an Autodesk API forum report confirms OwnerFamily.Name may be empty and Document.Title is filename-derived. The adapter now preserves the actual internal_family_name, reads document_title separately and exposes display_family_name with family_name_source. It prefers a provided OwnerFamily.Name; otherwise Document.Title is display-only fallback with name status REVIEW. If neither exists, it reports UNAVAILABLE / REVIEW. It never silently substitutes the title or filename as an independently observed internal name. COMPLETED remains lifecycle completion, not a metadata-quality or standards PASS. No family is renamed or saved.

Two regression checks were added for blank owner names and unavailable values; existing differing owner/title metadata checks confirm provenance. All 42 pure tests pass (17 M01 + 25 M02), and seven runtime sources compile with IronPython 2.7.12. Eleven fixture sizes/hashes still match the M00 manifest. Corrected display behavior in live Revit remains NOT_RUN pending a repeated controlled-folder run. Invalid-file and already-open cases, full document-set evidence and unavailable failure/version fixtures remain pending. No commit or push.

## M02 local evidence 02 — name provenance and final document count

Recorded 2026-12-12 (America/New_York). User supplied [15-m02-name-provenance-and-document-count.png](../screenshots/15-m02-name-provenance-and-document-count.png). Complete visible rows for elbow, Timber and Window-Fixed show COMPLETED, Document.Title display provenance, name status REVIEW, OwnerFamily.Name not provided, correct category/OST_* keys, format 2024, CLOSED_WITHOUT_SAVE, UNCHANGED and no read/close exception. The final line shows application document counts 2 before / 2 after. The top contains only the end of the door row; corrected door/cabinet name display is not independently inferred from the clipped screenshot.

PASS for corrected fallback presentation in the three visible rows and for the visible window lifecycle result. REVIEW accurately preserves unavailable internal owner names; it is not a standards finding. Together with screenshot 14, all five fixture lifecycle/category results have visible evidence across the two runs, though their complete corrected name fields are not all shown in one capture. Equal document counts are diagnostic and do not independently prove document-set identity. Invalid-file, already-open and unavailable-version/failure live cases remain pending. No commit, push or fixture modification was performed for this evidence update.

## M02 local evidence 03 — invalid file blocked before document open

Recorded 2026-12-12 (America/New_York). User supplied [16-m02-invalid-family-blocked-at-preflight.png](../screenshots/16-m02-invalid-family-blocked-at-preflight.png). The edge folder contains one candidate. Its M02 record shows ERROR / FILE_OPEN_ERROR at version_preflight, close NOT_OPENED, source UNCHANGED, metadata NOT_READ, no read/close error and exception type displayed as Exception. Application document counts are 2 before / 2 after.

PASS for the observed invalid-fixture preflight rejection and displayed preservation/count diagnostics. The metadata stays unread instead of being fabricated. No document-opening failure is inferred: the error was handled at BasicFileInfo preflight, and the code has no fallback to OpenDocumentFile. Equal document counts remain diagnostic only. The already-open protection check is the next local acceptance case; incompatible-release and induced read/close-failure live checks remain pending. No source/config changes, commit or push were performed for this evidence update.

## Development tracking policy adjustment — 2026-12-12

The user directed that resources not be excluded as private during active development, deferring privacy/publication cleanup. Removed privacy-only blocks from root/Project 05 ignore rules and made the current/historical Project 05 plans explicitly eligible. Older root-only privacy exclusions were also found in local .git/info/exclude; higher-priority root .gitignore negations override them without editing local Git metadata. Technical global rules follow those negations and still exclude generated/temp/environment artifacts within context folders.

Verified both Project 05 plans, root/project instruction/context names and all eleven selected fixtures are eligible, while all six known backups, outputs, sample journals, unselected RFA and technical artifacts remain ignored. No existing RFA was modified; no staging, commit or push was performed. This supersedes prior privacy-based exclusion decisions for the adjusted scope; other project ignore files remain unchanged.

## Authorized development publication for Cloud — 2026-12-12

The user authorized publishing the current project resources and tracking-policy changes so Cloud can access them. Prepared the current M02 implementation, 42-test suite, source-labelled name handling, screenshots 14–16, local acceptance procedure, updated handoff, root instructions and historical plan. M02 remains partially locally verified; already-open and other recorded gaps are not promoted to PASS. No M03 implementation or main merge is authorized.

Updated the handoff to a single current continuation state rather than conflicting historical starting prompts. The current PLAN.md/configuration/latest validation evidence are authoritative; the numbered plan is historical reference. No existing RFA or shared definition bytes were changed. The next commit/push transfers this development snapshot, not a claim of complete M02 integration acceptance.


## 2026-12-13 — Cloud M02–M06 implementation preparation

Starting revision: 2edf95310df335efdfafd56665ca3a54c2e6d667. Revit integration: NOT_RUN for this change; historical M02 PARTIAL evidence remains unchanged.

- M02: document identity preservation is checked after tool-owned closure; controlled regression covers equal counts with replaced documents and read failure closure/hash preservation.
- M03: plain-data family types, parameter metadata and storage-specific values implemented. Unknowns/errors are explicit; no CurrentType assignment. Duplicate parameter identities fail safely.
- M04: pure configurable evaluator implements seven checks with prerequisite and per-type outcomes, ambiguity REVIEW and separate inspection/compliance statuses.
- M05: sequential batch, between-file cancellation, safety stop, HTML summary, five frozen CSV tables, full audit.json and manifest implemented.
- M06: milestone review guide and local evidence checklist prepared. No actual Revit outcome added to the expected matrix.

Executed: `python3 -B -m unittest discover -s 05-family-library-auditor/tests -p 'test_m*.py' -q`: **58 tests PASS** (17 M01, 27 M02, 14 inventory/evaluation/batch/export tests). Includes all eleven manifest byte/hash checks, invalid preflight, relation/encoding checks, repeat file identity, cancellation, close-stop and read-failure isolation. Controlled adapters are not Autodesk integration evidence. The original M01 test assumed six ignored local backup files existed; it now compares discovery against backups actually present. Synthetic backup exclusion checks remain in M01.

Static: all 11 runtime sources parsed with CPython AST and Python 2-compatible lib2to3 grammar. `git diff --check` passed. Installed IronPython syntax command: NOT_RUN in Cloud. CPython emits a utcnow deprecation warning; that UTC implementation is retained for Python 2 compatibility.

Read-only preservation: fixture hash regression passed; no fixture or shared-definition modifications. Target API behavior, pyRevit forms, units/group identities and real export values require Windows acceptance. Follow MILESTONE_REVIEW.md and REVIT_INTEGRATION.md; do not infer acceptance from these tests.
