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

## Proposed removals after consolidation review

No files in this section have been deleted yet. Their essential technical
content is now retained in the current guidance, evidence, test assets and Git
history. These are development/historical references, not current instructions.

| Candidate | Preserved replacement |
|---|---|
| ../PLAN.md | README, ARCHITECTURE, INPUT_CONTRACT and VALIDATION |
| CODEX_CLOUD_HANDOFF.md | README install/use and ARCHITECTURE maintenance boundaries |
| MILESTONE_REVIEW.md | VALIDATION reproduction and OPERATIONS |
| PREPARATION_CHECKS.md | Fixture manifest, preservation evidence and final acceptance |
| test-environment.md | README environment, VALIDATION fixture/input evidence |
| LOCAL_VALIDATION.md | VALIDATION evidence index, ACCEPTANCE_SUMMARY and original reports |
| ../tests/LOCAL_VALIDATION.md | VALIDATION current reproduction procedures |
| ../tests/type_name_evidence.csv | Verified P05 export evidence and actual final five-family preview |
| ../tests/ADAPTER_SCENARIOS.md | VALIDATION test coverage map and existing automated tests |

Also redundant: the .gitkeep placeholders in examples/, screenshots/,
src/FamilyParameterTools.extension/lib/ and the production pushbutton folder,
because these directories now contain retained files. Python __init__.py is
required and is not a removal candidate.

Keep the immutable producer snapshot: test_acceptance.py checks its exact SHA-256.
Do not delete evidence, approved CSVs, source families or the dormant rollback
harness with the historical documents. Preserve complete Git history.
Review and authorize the concrete removal set before applying it.
