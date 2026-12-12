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
