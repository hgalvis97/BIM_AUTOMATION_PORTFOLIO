# M02–M06 implementation and local learning guide

Implementation branch: feature/05-family-library-auditor. Starting SHA: 2edf95310df335efdfafd56665ca3a54c2e6d667. No merge or push performed. All new Revit acceptance cases are NOT_RUN. M02 historical screenshots remain partial evidence only.

## Architecture and review order

Plain dictionaries cross the Revit boundary. Configuration and discovery run first; family_reader owns safe lifecycle and hashing; inventory reads within that lifetime; standards evaluates plain data; batch assigns run/file identities; exports writes normalized tables plus full audit.json. No API objects are intentionally retained after Close(False).

### M02 — Lifecycle corrections

Review family_reader.py and tests/test_m02.py. Application.Documents and Document.Equals establish document identity; matching counts alone cannot prove preservation. BasicFileInfo.Extract must establish current format before Application.OpenDocumentFile; extraction failure remains FILE_OPEN_ERROR at version_preflight, never a claimed failed open. Document.Close(False) is called only on a tool-owned document. SHA-256 is compared before opening and after closure. Ownership uncertainty, closure failure, identity changes or hash failure stop the remaining batch.

Local procedure: follow M02_MANUAL.md; open the controlled door as a user, run inspection from the practice project and verify it remains open. Repeat with a closed compatible family; compare complete document sets and hashes. Capture phase, close status, provenance and preservation output. Document.Title is a labelled display fallback; it never populates internal_family_name. Unsupported release and induced failures remain NOT_RUN until safe disposable inputs/harnesses exist.

### M03 — Inventory

Review inventory.py. FamilyManager.Types and Parameters enumerate definitions without assigning CurrentType. FamilyParameter.Id, IsShared, GUID, IsInstance, IsReadOnly and Formula preserve metadata. Definition.GetDataType and GetGroupTypeId use Forge identities; SpecTypeId.String.Text and GroupTypeId.IdentityData normalize current requirements without localized labels. FamilyType.HasValue and AsString/AsInteger/AsDouble/AsElementId read each type. UnitUtils converts known Length values to mm; other doubles explicitly retain Revit internal units and spec identity. ElementId values remain document-local references, not global IDs. Instance defaults are unsupported observations, never placed-instance values.

Local procedure: independently inspect each controlled family in Family Types, record actual names/counts, shared GUID, scope, data type, group and every relevant type value. Close without saving, run the audit and compare audit.json and the three inventory CSV tables. Capture the multi-type door/cabinet, blank value, Timber conflict GUID and elbow instance binding. Read errors, unsupported storage and missing metadata must remain explicit. Definition-file group provenance is not inferred from the family UI group. Duplicate parameter keys fail safely instead of merging records.

### M04 — Standards

Review standards.py and config/family_standards.json. Evaluation has no Autodesk imports. Canonical GUID takes precedence over a same-name candidate; ambiguity requires REVIEW. Missing definitions produce MISSING_PARAMETER and downstream NOT_APPLICABLE. Nonshared definitions cannot pass GUID identity. Wrong instance scope produces WRONG_PARAMETER_SCOPE; defaults are not tested as required type values. Nonblank checks target each actual type. Unknown metadata and errors cannot produce overall PASS. Inspection COMPLETED and compliance FAIL are independent.

Local procedure: compare all five controlled families with tests/expected_results.csv. Expected deliberate findings: door PASS, window MISSING_PARAMETER, cabinet EMPTY_VALUE on actual blank types, elbow WRONG_PARAMETER_SCOPE, Timber GUID_MISMATCH. Record additional observed violations without suppressing them. Inspect invalid-family.rfa separately: FILE_OPEN_ERROR at version_preflight, no parameter rows. Capture report and actual target rows for each case. No fixture-specific results are hardcoded.

### M05 — Batch and exports

Review batch.py, exports.py and script.py. Batch processing is sequential, cancellation is checked only between files, and each discovered file receives a terminal outcome. Safety stops mark remaining files CANCELLED. A stable user-supplied library ID and relative filename determine file_id; hashes identify revisions. CSV headers remain schema 1.0.0, UTF-8 without BOM, CRLF and standard quoting. Each unique run directory contains five CSV tables, audit.json and manifest.json. Manifest counts reconcile processing statuses and table rows. The JSON retains lifecycle, name provenance and extended inventory metadata. Raw exception messages and absolute source paths are not exported. Output write failures are reported; a partially written run has no valid manifest and must not be consumed.

Local procedure: add this project's src directory to pyRevit Custom Extension Directories, preserving existing entries; reload. Use VDC > Content Tools > Revit Family Library Auditor > Audit and export (M03-M05). Select config/family_standards.json, then the controlled folder, then a stable logical library ID. Reports go under outputs/<audit_run_id>. Verify inspection/compliance independently, counts, keys, per-type values, accents and CSV quoting. Repeat the same library ID to verify stable file IDs and distinct run IDs. Test mixed valid/invalid disposable copies, empty input, cancellation and already-open protection. Capture summaries, export samples, source hashes and complete before/after document identities.

### M06 — Acceptance preparation

Review tests/REVIT_INTEGRATION.md and the unchanged expected matrix. Run standalone checks from repository root:

```text
python -B -m unittest discover -s 05-family-library-auditor/tests -p "test_m*.py" -q
```

On Windows run tests/check_ironpython_syntax.ps1 with the actual installed engine. Cloud CPython/grammar checks do not establish IronPython runtime or Revit compatibility. Execute P05-T01–T08 locally; record SHA, build, active engine, inputs/hashes, expected/actual, status and evidence path. Screenshots of names alone do not establish GUID identity.

## Milestone evidence checklist

| Milestone | Required evidence | New Revit status |
|---|---|---|
| M02 | Already-open skip; identity sets; current/unsupported preflight; Close(False); unchanged hashes; failure handling | NOT_RUN |
| M03 | Independent types/counts, GUIDs, storage/spec/group/scope, per-type values and explicit unknowns | NOT_RUN |
| M04 | All six fixture outcomes, actual affected types, additional violations and REVIEW cases | NOT_RUN |
| M05 | Mixed batch, cancellation, empty folder, reconciled CSV/JSON and stable relational keys | NOT_RUN |
| M06 | Exact Windows/Revit/pyRevit/IronPython versions, actual command outputs and acceptance signoff | NOT_RUN |

Preserve all eleven fixture bytes. Never upgrade, save or modify tracked families. Do not infer full acceptance from mock tests, grammar checks or historical screenshots. No performance savings or full MVP acceptance are claimed.
