# Revit Template Standards Auditor

Revit 2024.3, English UI, pyRevit 7.1, IronPython.
Read-only MVP: View Templates, View Filters, shared project parameters/bindings,
standards comparison and CSV reporting. System families/additional content are optional.

Status: synthetic Cloud inputs published in initial commit 1940118; real model preparation
update published in b13aa7c. M01 contract loading/validation is implemented locally.
M01 loader tests: 29 passed on CPython 3.12.3. Comparator and Revit integration: NOT_RUN.

- [Plan](PLAN.md)
- [Cloud handoff](CODEX_CLOUD_HANDOFF.md)
- [Contract](docs/data-contract.md)
- [Model preparation and deviations](docs/test-environment.md)
- [Revit integration](REVIT_INTEGRATION.md)
- [Manifest](tests/fixture_manifest.csv)

config/template_standard.json and tests/fixtures are synthetic regression resources.
config/revit_template_standard.json is MANUAL_REPORTED and uses the reused shared definition.
reference.rvt and target.rvt are saved manual fixtures; their internal configuration is
supported by partial screenshots/user confirmations, not independent API extraction.
tests/revit_expected_results.csv is a scoped manual oracle; synthetic expected_results.csv
remains separate. All actual results stay NOT_RUN.

Selected RVTs use raw binary Git storage without LFS. Refresh hashes after saving/closing.
Preserve sources; use disposable local integration copies.
Development now continues locally. See docs/m01-validation.md for M01 API and evidence.
