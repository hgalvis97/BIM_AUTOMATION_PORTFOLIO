# Documentation Map

## Current technical guidance

| Document | Purpose |
|---|---|
| ../README.md | Installation, safe first preview, execution and project entry point |
| ARCHITECTURE.md | Module ownership, data flow, Revit APIs and maintenance boundaries |
| OPERATIONS.md | Input workflows, overwrite, idempotency, reports, recovery and troubleshooting |
| INPUT_CONTRACT.md | JSON/CSV schema and operation/eligibility rules |
| VALIDATION.md | Test commands, fixture preservation, live reproduction and evidence index |
| ACCEPTANCE_SUMMARY.md | Final verified scope, known limitations and unexecuted work |
| P05_EXPORT_CONTRACT_v1.md | Immutable producer-contract snapshot used by compatibility checks |
| EXPORT_CONTRACT_PROVENANCE.md | Snapshot source and raw-byte identity |

Use the current documents above for implementation/maintenance decisions.
Source code, actual reports and the explicit matrix statuses take precedence over
historical planning language. No personal learning materials or NotebookLM
resources are required to install or maintain the tool.

## Evidence and test assets to retain

- evidence/: selected actual local reports, hashes and offline comparison results.
- ../screenshots/: actual user-supplied Revit captures with scope described in VALIDATION.md.
- ../tests/expected_results.csv: 27 scenarios with actual local/adapter/pending distinctions.
- ../tests/fixture_manifest.csv: immutable 13-resource provenance and baseline hashes.
- ../tests/inputs/: reproducible approved/rejection scenario CSVs.
- ../tests/M02_ROLLBACK.md and ../tests/local-harness/: dormant real rollback reproduction.
- ../config/: canonical/conflicting definition TXT, safe JSON and approved main CSV.
- ../sample-models/: eleven exact tracked fixture files; preserve raw bytes.

Raw run folders, temporary scenario copies and local environment state remain
ignored. Do not delete them as part of documentation consolidation; they may
still be useful for reproducing or troubleshooting the operator's results.

## Maintenance

Historical development plans, Cloud handoffs, superseded validation narratives
and redundant placeholders were removed after their technical content was
consolidated. They remain available in Git history. Use the current references
above rather than restoring old planning status as present-day documentation.

Retain the immutable producer snapshot: test_acceptance.py checks its exact
SHA-256. Evidence, approved CSVs, source families and the dormant rollback
harness are retained. Python __init__.py is required.
