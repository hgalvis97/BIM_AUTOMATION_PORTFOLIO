> Current implementation update (2026-12-13): M02 identity review and M03–M05 code are implemented; M06 acceptance preparation is available in [the milestone review guide](docs/MILESTONE_REVIEW.md). Earlier descriptions of unimplemented features below are historical baseline context. New live Revit acceptance remains NOT_RUN; M02 historical acceptance remains PARTIAL.

# Project 05 — Revit Family Library Auditor

Technical development plan v4.3 — M00/M01 published; M02 implemented, local acceptance partial; development package authorized for publication.

Branch: `feature/05-family-library-auditor`. Target: Revit 2024.3, English UI, pyRevit 7.1, IronPython, Windows. M01 local acceptance: **RECORDED** (four screenshot-observed cases, two user-reported cancellations); M02 integration is **PARTIAL**; M03–M06 remain **NOT_RUN**. M02 lifecycle/metadata reading is implemented locally; parameter inventory and audit evaluation are not implemented.

## Objective and scope

Inventory and audit loadable Revit families on disk without saving them. Extract categories, types, shared parameter identity and supported type values; evaluate configurable residential content requirements; export reusable tables for projects 06, 10 and 11.

MVP: explicit folder selection, nonrecursive discovery, validated JSON, sequential processing, document lifecycle handling, metadata/type inventory, standards findings, pyRevit summary and CSV/manifest exports. Exclude geometry certification, edits, version upgrades, recursive scanning, loaded-project EditFamily workflows, duplicate-content management and WPF UI from the MVP.

All seven current checks apply to every selected family. Do not add category restrictions from older examples. Original files are reference data; the five controlled files plus invalid fixture are acceptance inputs. The edge-case folder is separate, so nonrecursive folder scanning must be tested in separate runs or via a test harness selecting those paths explicitly.

## Authoritative preparation resources

- [Configuration](config/family_standards.json) and [contract](docs/CONFIGURATION.md).
- [Shared definition](config/shared_parameters.txt) and [conflict definition](config/shared_parameters_conflict.txt).
- [Expected results](tests/expected_results.csv), [eleven-file manifest](tests/fixture_manifest.csv), [local inventory](tests/fixture_inventory.csv).
- [Environment](docs/test-environment.md), [local integration procedure](tests/REVIT_INTEGRATION.md), [manual checklist](tests/manual_test_plan.md).
- [Screenshot evidence](screenshots/README.md), [validation log](docs/VALIDATION_LOG.md), [Cloud handoff](docs/CODEX_CLOUD_HANDOFF.md).

The canonical shared GUID is `f19af914-3a22-451e-b58d-4f82c4903b87`; the conflict GUID is `2a34579b-a651-42e1-ba25-6deb7bf530f6`. Both definitions share name Portfolio_ContentCode, TEXT and definition group Portfolio_Standards. Family requirements are shared, Text, Type, Identity Data and nonblank on every type. Treat unknown metadata as unevaluated, never as PASS.

## M00 — Preparation completion boundary

Eleven selected files and their hashes are available for staging: five originals, five controlled families, one explicitly invalid text fixture. Six numbered backups remain ignored. The technical plan, configuration, fixtures, expected matrix and local acceptance instructions form the Cloud input package. No binary has been modified by this preparation.

The user prepared the intentional conditions manually. All independent Revit/API results remain NOT_RUN; exact types/counts, all values, category identities and Timber GUID evidence still require local confirmation. M00 technical preparation completion does not certify those conditions or complete M01.

## Architecture and safety

Reserve one entrypoint at `src/FamilyAuditTools.extension/VDC.tab/Content Tools.panel/Revit Family Library Auditor.pushbutton/script.py`, with uniquely prefixed helper modules under `src/FamilyAuditTools.extension/lib/` to avoid collisions.

Separate discovery, configuration validation, document reading, pure rule evaluation and reporting. Pass plain dictionaries between the Revit boundary and pure modules; do not carry live Revit objects into serialization. Runtime code must be compatible with the verified IronPython engine; keep CPython-only testing libraries outside that runtime.

Read through Application.OpenDocumentFile only after compatibility/open-document preflight. Confirm all relevant API signatures against Revit 2024 documentation and local execution; do not assume BasicFileInfo supports every required RFA check. Exclude files requiring upgrades rather than letting an open operation upgrade them as an undocumented side effect. Close only documents opened by the tool, using Close(False) in finally; record close failures. Do not start Transactions, change parameters, select a family type to write values, or save documents. Skip documents already open by the user.

Read FamilyManager types and parameters. Read supported FamilyType values with the correct storage-specific method and preserve missing, unset, unsupported and error states. Do not interpret family instance defaults as placed-instance values. Normalize units only for supported known quantities. Identify shared parameters by GUID and built-in metadata by stable API identity, independently of localization.

## M01 — Discovery and configuration validation

Build: one pyRevit entrypoint and folder picker; deterministic nonrecursive .rfa enumeration; exclude numbered backups case-insensitively; validate schema 1.0.0, UUIDs, shared/type/value policy, unique rule IDs and supported checks before opening any document. Keep pure validation separate from UI and Autodesk imports.

Test: empty folder, cancel, deterministic ordering, uppercase extensions, unrelated files, backup exclusion, all provided configuration keys and invalid/inconsistent/unknown schemas. Cloud may hash/list RFA bytes but cannot read their Revit metadata.

Acceptance: list/count match expected inputs, cancellation opens no documents, malformed configuration prevents processing. Log exact executed commands and results; leave Revit UI checks NOT_RUN in Cloud.

Suggested commit: `feat(p05): discover family files and validate rules`.

## M02 — Family document lifecycle

Implementation status: code and 25 controlled-adapter tests; Revit acceptance PARTIAL (screenshots 14–16). See [M02_MANUAL.md](tests/M02_MANUAL.md) and [API decisions](docs/M02_API_NOTES.md). The user authorized the current package commit/push for Cloud access; this does not complete pending M02 acceptance.

Build: safe open/read/close wrapper, family-document/category checks, already-open skip, invalid/incompatible file errors and per-file outcome. Document how upgrade preflight is verified before relying on it.

Test: a compatible closed copy, intentional invalid file, already-open family, unsupported release, failure during reading and close handling. Compare document sets and source hashes before/after locally.

Acceptance: correct family/category identification, no leaked tool-owned documents, user documents stay open, no changed files, errors isolated per file. Simulations may exercise orchestration only; they cannot establish Autodesk behavior.

Suggested commit: `feat(p05): inspect family documents safely`.

## M03 — Type and parameter inventory

Build: categories, actual type names, definition names, shared GUIDs, storage/data types, type/instance scope, family UI group and supported per-type values. Separate definitions from values and use deterministic local keys.

Test: at least one independently confirmed multiple-type fixture, shared/nonshared parameters, empty/unset values, formulas and unsupported storage. Keep the single-type elbow unchanged.

Acceptance: inventory agrees with Family Types and independent metadata inspection; no invented GUIDs/counts, no silent unsupported values, no conflation of type and instance scope.

Suggested commit: `feat(p05): extract family types and parameter metadata`.

## M04 — Standards evaluation

Build: pure evaluation of the seven checks in CONFIGURATION.md. Differentiate parameter absence, nonshared identity, wrong GUID, wrong data type/scope/group and empty per-type values. Respect prerequisites so missing identity does not generate false secondary failures. Support PASS, FAIL, REVIEW, NOT_APPLICABLE and ERROR explicitly.

Test: synthetic DTOs for each condition plus additional nonshared/wrong-type/wrong-group/read-error cases. Use the six supplied file outcomes for later local acceptance; do not force expectations if actual fixtures contain extra violations.

Acceptance: one finding per applicable target/rule, precise expected/actual diagnostics, no PASS for unknown data. Do not add category exclusions to the residential standard.

Suggested commit: `feat(p05): evaluate configurable family standards`.

## M05 — Batch summary and exports

Build: sequential processing, timestamps/durations, per-file exceptions, safe cancellation between files, pyRevit summary and normalized CSV/JSON exports. Write generated reports only under outputs or an explicitly selected output directory.

Test: mixed valid/invalid inputs, UTF-8 accents/commas, invariant numbers, output creation, relational keys and count reconciliation. Verify every discovered file receives a terminal result, including cancellation/skips.

Acceptance: errors do not stop unrelated files, totals reconcile, readable CSV, no absolute private paths in published evidence, no file modification.

Suggested commit: `feat(p05): export audit results and batch summary`.

## Export contract v1.0.0 (frozen conventions for future M05)

- `families.csv`: audit_run_id, library_id, file_id, content_hash, relative_path, internal_family_name, category_key, type_count, scan_status, error_code.
- `family_types.csv`: audit_run_id, file_id, type_key, type_name.
- `family_parameters.csv`: audit_run_id, file_id, parameter_key, name, shared_guid, binding, data_type, storage_type.
- `family_values.csv`: audit_run_id, file_id, type_key, parameter_key, value, unit, value_status.
- `findings.csv`: audit_run_id, file_id, target_key, rule_id, result, severity, expected, actual, message.
- `manifest.json`: schema/standard versions, UTC timestamps, counts and exported filenames.

File identity derives deterministically from library_id and normalized relative path; content hash identifies a revision, not business identity. Type/parameter keys are file/revision-local; shared GUIDs identify definitions. Do not use Revit element IDs as global keys. The frozen encoding, null/value-status, key-normalization and enum conventions are in [EXPORT_CONTRACT.md](docs/EXPORT_CONTRACT.md); no exporter is implemented yet. Breaking changes require schema version/migration notes. The M00 input CSVs are fixtures, not fabricated audit exports.

## M06 — Local acceptance and handoff

Build: run the implemented workflow in the actual target Revit environment using [REVIT_INTEGRATION.md](tests/REVIT_INTEGRATION.md). Record actual SHA/build/engine, outcomes, screenshots, unchanged source hashes, output samples and limitations. Prepare sanitized reports for downstream consumers.

Test: all eight scenarios below, six fixture outcomes, controlled errors/cancellation and before/after hashes. Confirm expected metadata independently before declaring acceptance.

Acceptance: critical checks pass with real Revit evidence; remaining unexecuted cases are explicit. Cloud pure tests and mock results remain separate from REVIT_TESTED. Publication requires explicit authorization and content-use/privacy review.

Suggested commit: `docs(p05): record verified family audit workflow`.

## Integration matrix

| ID | Scenario | Expected behavior | Actual |
|---|---|---|---|
| P05-T01 | Empty folder / cancel | No opened documents or unhandled errors | NOT_RUN |
| P05-T02 | Compliant multi-type family | Accurate inventory and PASS when independently confirmed | NOT_RUN |
| P05-T03 | Missing parameter / blank value | Distinct missing/empty findings with actual targets | NOT_RUN |
| P05-T04 | Wrong GUID / scope | Identity/scope findings without name-only match | NOT_RUN |
| P05-T05 | Unsupported metadata / non-applicable future rule | REVIEW / NOT_APPLICABLE as appropriate, never fictitious PASS | NOT_RUN |
| P05-T06 | Invalid/incompatible/already-open file | Explicit error/skip, preserve user documents | NOT_RUN |
| P05-T07 | Mixed batch / cancel between files | Terminal statuses, reconciled totals and safe closure | NOT_RUN |
| P05-T08 | Hashes / UTF-8 CSV | Sources unchanged, exports readable and consistent | NOT_RUN |

## Definition of done and handoff

MVP requires implemented workflow, executed relevant pure checks, real Revit acceptance, unchanged source evidence, reconciled report data and documented limitations. Measure manual and automated timings on the same sample; do not invent savings. Current M00 is preparation only.

Project 06 consumes the standard/findings, 10 consumes inventory and hashes, and 11 consumes exported tables/manifest. They must not require importing private instructions or this project's runtime modules. Handoffs include branch/SHA, schema/standard versions, actual paths, implemented scope, executed commands, local results, limitations and next acceptance step.

## Cloud starting task

Read this plan, CONFIGURATION.md and CODEX_CLOUD_HANDOFF.md. Resume only the milestone explicitly authorized by the user; M01 is complete and M02 has pending local acceptance. Edit only this project. Preserve all eleven binary/text fixture bytes, private local plans and unrelated projects. Use fixture files for discovery/hash checks and synthetic DTOs for pure rule tests. Do not install Revit, claim Autodesk runtime execution, publish, merge, or advance milestones without authorization.
