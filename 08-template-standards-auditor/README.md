# Revit Template Standards Auditor

Read-only standards auditing for Revit 2024.3, English UI, pyRevit 7.1 and IronPython.
Status: Cloud preparation only. No auditor or pyRevit command is implemented.
Pure comparator tests: NOT_RUN. Revit automation integration: NOT_RUN.

MVP: View Templates, View Filters, shared project parameters/bindings, comparison and CSV.
System families and additional residential content are optional.

- [Development plan](PLAN.md)
- [Cloud handoff](CODEX_CLOUD_HANDOFF.md)
- [Data contract](docs/data-contract.md)
- [Local integration](REVIT_INTEGRATION.md)
- [Manual preparation](docs/test-environment.md)
- [Synthetic expected results](tests/expected_results.csv)
- [Fixture manifest](tests/fixture_manifest.csv)

Comparison JSON/CSV fixtures are SYNTHETIC, never exported from Revit.
reference.rvt is an in-progress manual fixture, not an independently verified standard.
target.rvt and final evidence screenshots are missing.
Manifest hashes prove byte identity, not model validity/configuration.
Selected RVTs use raw binary Git storage without LFS. Refresh hashes after saving/closing.
Preserve originals and use disposable integration test copies.
Cloud can implement pure logic in parallel; Revit validation remains local.
Remote availability requires separately approved commit and push.
