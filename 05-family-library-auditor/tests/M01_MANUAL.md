# M01 local pyRevit acceptance

Actual status: **M01 LOCAL ACCEPTANCE COMPLETE WITHIN THE RECORDED SCOPE**. Screenshot evidence covers button/configuration loading, controlled/edge/empty folder summaries and unsupported-schema rejection. Both cancellation paths passed according to the user. Other malformed-configuration variants and filesystem edge cases have pure-test coverage only. This does not verify M02 document opening or family metadata.

## Load the extension

From the repository root, register the directory containing the extension using the installed CLI syntax:

```powershell
pyrevit extensions paths add "$((Get-Location).Path)\05-family-library-auditor\src"
```

This changes the user's pyRevit search paths; it has not been executed by this implementation. Alternatively add that absolute `src` directory in pyRevit Settings > Custom Extension Directories. Register this project's `src` once, not the repository root and not a second copy of the same extension. Reload pyRevit or restart Revit as appropriate. Do not replace existing project extensions.

In Revit 2024, locate **VDC > Content Tools > Family Library Auditor**. Record the actual Revit build, pyRevit version and engine. The installed IronPython 2.7.12 assembly was used for compilation only; the active engine in Revit still needs confirmation.

## Execute M01 only

1. In the updated workflow selector, choose **Discover files (M01)**, then select `config/family_standards.json`. The dialog defaults to this project's config directory.
2. Select `sample-models/02-controlled-test-families/`. Expect **5 RFA candidates and 6 excluded backups**, sorted case-insensitively by filename. No parameter audit results should appear.
3. Select `sample-models/03-edge-cases/` in a separate run. Expect **1 candidate**, invalid-family.rfa. M01 intentionally does not detect its invalid contents; FILE_OPEN_ERROR belongs to M02.
4. Select an empty disposable folder under ignored outputs. Expect zero candidates and a normal summary.
5. Cancel the JSON dialog, then separately cancel the folder dialog. Each run should exit quietly with no summary or documents opened.
6. Create a disposable JSON copy under outputs. Try malformed JSON, schema_version 2.0.0, duplicate keys, empty rules and wrong binding. Expect a preflight alert before the folder picker/discovery. Do not edit the canonical config to perform these checks.
7. Compare the filename list with Explorer, excluding numbered backups. Subdirectories, symbolic links and unrelated extensions are not candidates. Opening a locked RFA is not part of this milestone.
8. Confirm no new family documents were opened. Verify all eleven file hashes against fixture_manifest.csv and record screenshots/results in VALIDATION_LOG.md.

Configuration and filename text must display literally in the HTML output. Names containing markup must not execute as markup. File contents are not read by discovery.

## Pure checks already available

From the repository root with CPython 3.12:

```powershell
python -B -m unittest discover -s 05-family-library-auditor/tests -p test_m01.py -v
```

If `python` resolves to the Windows Store alias, use the actual Python executable installed on the machine. The implementation used the bundled CPython 3.12.14 runtime. Tests use stdlib unittest/mock, with disposable files only in ignored project outputs. No runtime dependency was added.

The optional syntax check uses the already installed pyRevit IronPython 2.7 assembly:

```powershell
powershell.exe -NoProfile -File 05-family-library-auditor/tests/check_ironpython_syntax.ps1
```

This compiles the current runtime sources without executing them or importing pyRevit. It does not verify dialog behavior, JSON library availability inside the actual Revit engine or Revit integration. Pure-test mocks cover enumeration failures/collisions and callbacks, not Autodesk document behavior.

Local evidence update: the user completed step 3; [11-m01-invalid-family-discovery.png](../screenshots/11-m01-invalid-family-discovery.png) shows one candidate and zero backups. Step 4 can use the prepared empty outputs/m01-empty directory. Remaining UI cases are NOT_RUN.

Local evidence update: step 4 completed; [12-m01-empty-folder-discovery.png](../screenshots/12-m01-empty-folder-discovery.png) shows zero candidates and zero backups with the normal empty-folder message. Both cancellation points and invalid-configuration UI cases remain NOT_RUN.

## Local acceptance summary — 2026-12-12

| Case | Result | Evidence |
|---|---|---|
| Loaded button, valid JSON, controlled folder | PASS | Screenshot 10: seven validated checks, 5 candidates / 6 backups |
| Edge-case folder | PASS | Screenshot 11: invalid-family.rfa candidate, 1 / 0 |
| Empty folder | PASS | Screenshot 12: 0 / 0 and normal empty message |
| Cancel configuration selection | USER_REPORTED_PASS | User confirmed both cancellation steps |
| Cancel folder selection | USER_REPORTED_PASS | User confirmed both cancellation steps |
| Unsupported schema 2.0.0 | PASS | Screenshot 13: expected preflight alert |
| Fixture preservation after manual runs | PASS | Eleven current sizes and hashes match M00 manifest |

Earlier NOT_RUN notes in this document describe the previous checkpoints. The table above is the current M01 result summary. Other configuration errors were exercised through pure tests; no live UI result is inferred for them. Full document lifecycle and parameter integration checks remain NOT_RUN until their milestones are implemented and executed.
