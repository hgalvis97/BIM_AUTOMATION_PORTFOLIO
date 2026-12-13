# M02 local lifecycle acceptance

Actual Revit status: **PARTIAL**. The first screenshot shows four complete lifecycle/category rows but blank owner names; corrected source-labelled display is pending repeat validation. The adapter was implemented against Revit 2024 API references and the installed RevitAPI.xml. CPython tests use controlled adapters and do not prove Autodesk runtime behavior.

## Entry and scope

Reload pyRevit. The existing button now asks for **Discover files (M01)** or **Inspect families (M02)** before the JSON and folder dialogs. Cancelling the mode selector exits. M01 remains filename-only. M02 opens only confirmed current-version files and reads OwnerFamily name/category, then closes without saving. It does not inventory types/parameters, evaluate the seven standards rules against metadata or export audit tables.

Run from a practice project in Revit 2024.3. Save any user work manually, then close fixture families before the first test. Do not save, upgrade or modify tracked fixtures during acceptance. Record the commit/code snapshot and actual Revit/pyRevit/engine versions; current M02 code is uncommitted and based on 6154a66.

## Checks

| ID | Procedure | Expected behavior | Actual |
|---|---|---|---|
| M02-L01 | Select Inspect families, canonical JSON and controlled folder | Each compatible closed RFA gives COMPLETED, correct family/category, CLOSED_WITHOUT_SAVE and UNCHANGED | NOT_RUN |
| M02-L02 | Repeat with 03-edge-cases | invalid-family.rfa gives ERROR / FILE_OPEN_ERROR at version_preflight, without attempting document open | NOT_RUN |
| M02-L03 | Open one controlled RFA manually, then run the same folder from a practice project | That file gives SKIPPED_ALREADY_OPEN / ALREADY_OPEN; it stays open and untouched | NOT_RUN |
| M02-L04 | Supply authorized disposable older/newer-release RFA | SKIPPED_INCOMPATIBLE / VERSION_NOT_CURRENT, no attempted upgrade/open | NOT_RUN; fixture not supplied |
| M02-L05 | Compare actual metadata to independent manual inspection | Actual OwnerFamily name, display category and stable OST_* key agree | NOT_RUN |
| M02-L06 | Compare documents and source hashes before/after | Tool-owned files close, user documents stay open; all tracked source bytes unchanged | NOT_RUN |
| M02-L07 | Controlled read or close failure through a local test harness | Read exception still attempts Close(False); close false/exception is explicit and stops subsequent files | NOT_RUN; controlled-adapter tests only |
| M02-L08 | Repeat M01 mode and cancel each selector | M01 counts/cancellation remain correct; no family document opened | NOT_RUN for updated mode selector |

The initial UI summary is discovery preflight; M02 results follow below it. Seven validated checks means the JSON is structurally valid, not that any family passed a standards audit. COMPLETED describes metadata inspection only, not standards compliance. A category without a built-in identity is marked REVIEW with an empty category_key.

## Version gate

`BasicFileInfo.Extract(path)` is documented to accept RFA. The adapter disposes the info object even when a property read fails. It requires Format equal to host VersionNumber, IsSavedInCurrentVersion true and IsSavedInLaterVersion false. Other readable versions are skipped. Failed/unknown extraction reports FILE_OPEN_ERROR at version_preflight, with no fallback OpenDocumentFile call. Such a failure does not by itself prove corruption; old or changed storage formats may also be unreadable.

First confirm this gate on a known closed current-version fixture locally. If all valid fixtures fail preflight, capture the exact phase/exception; do not disable the gate or open unknown versions to force progress. Documented API support is not the same as verified behavior on the supplied files.

## Ownership, closure and hashes

Application.Documents is inspected before work and again just before opening. Matching canonical local paths are skipped, including unsaved changes in an already-open RFA. Unsaved documents with no path still belong to the user and are protected by identity. A returned object matching a protected document is not claimed or closed. Uncertain ownership stops subsequent inspection rather than guessing.

Only the returned, newly owned document is closed, in finally, by `Close(False)`. It is never activated in the UI and no Transactions or saves are used. Both read_error and close_error are retained if both fail. A failed close/uncertain ownership stops later files and leaves manual review instructions; the tool does not close arbitrary leftover/user documents or silently retry a save.

SHA-256 is read before version checking, rechecked just before open, and read again afterward. Already-open files are skipped before hashing to avoid touching user-locked files. Hash failures are explicit, not an UNCHANGED claim. Changes or final hash failures stop further files. Concurrent external edits and path aliases/hardlinks are not certified by this mechanism; the ownership guard protects known document objects but is not a filesystem lock.

The final application document counts are diagnostics only: equal counts do not independently prove equal document sets. Confirm the actual user/tool document lifecycle locally and recheck all eleven fixture hashes against fixture_manifest.csv. No model changes were made by the implementation/pure checks.

## Evidence and completion

Capture successful metadata, invalid-file error and already-open skip separately; record actual names/keys/phase/close/preservation results. Keep exact expected fixture parameter conditions unchanged; M02 does not verify them. If closing fails, stop and inspect Revit manually before retrying.

Unsupported-release, read-failure and close-failure live checks remain NOT_RUN until suitable disposable data/harnesses are available. Never promote controlled-adapter tests to Revit integration evidence. Record actual outcomes in VALIDATION_LOG.md before authorizing M03.

## First local result and repeat check

Screenshot 14 records current-version/category inspection and CLOSED_WITHOUT_SAVE / UNCHANGED for four complete rows. The window result and final counts are clipped. OwnerFamily.Name is empty in the visible rows. The revised output now shows Family display, name source, name status, raw OwnerFamily.Name and document title separately. Repeat the same run after reload and capture those fields, then scroll to capture the final window and document counts.

Document.Title fallback is a display label; name status REVIEW explicitly means the internal owner name is unavailable. It does not mean document opening/closure failed and does not report a parameter compliance result. If the actual owner name exists, it must take precedence even when the document title differs. Do not rename fixtures to remove REVIEW.

## Local repeat evidence

Screenshot 15 confirms source-labelled Document.Title fallback for three complete rows (elbow, Timber and window), category identity, closure/preservation and document counts 2 / 2. Internal names remain explicitly unavailable/REVIEW. Together with screenshot 14, the five lifecycle/category results have partial real evidence across two runs. Corrected door/cabinet name fields are not visible in screenshot 15. M02-L02 invalid-file and M02-L03 already-open live checks remain NOT_RUN.

## Invalid-fixture local evidence

M02-L02: PASS for the observed result in screenshot 16: ERROR / FILE_OPEN_ERROR, version_preflight, NOT_OPENED, UNCHANGED, metadata NOT_READ and document counts 2 / 2. Earlier NOT_RUN notes for this case are superseded by this recorded result. M02-L03 already-open protection remains NOT_RUN.
