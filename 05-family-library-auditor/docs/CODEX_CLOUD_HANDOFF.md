# Codex Cloud handoff — M00

Technical preparation is finalized for staged review. No implementation work is authorized by this document alone. Commit and push require the user's approval; Cloud cannot use files that remain only in the local index until an approved commit is pushed to the branch.

## Start here

Read [PLAN.md](../PLAN.md), [configuration contract](CONFIGURATION.md), [test environment](test-environment.md), [expected results](../tests/expected_results.csv), [manifest](../tests/fixture_manifest.csv) and [local integration procedure](../tests/REVIT_INTEGRATION.md). The project README provides the resource index.

Work only in `05-family-library-auditor/` on `feature/05-family-library-auditor`. Preserve every selected fixture byte and both shared parameter files. Do not change other projects, root contracts or private instructions. Private local AGENTS/context/master-roadmap files are not dependencies and must not be published.

## Available fixtures

- Five original families: historical baseline; preserve unchanged.
- Five controlled families: manually prepared door/window/cabinet/elbow/Timber conditions.
- One invalid-family.rfa: intentional plain text for open-error handling.
- Use the exact eleven selected paths from the manifest rather than a broad wildcard selection. Numbered backups are local-only and ignored.

There are **five** valid family filenames, each appearing in original and controlled folders, plus one invalid filename. Discovery should scan the controlled and edge-case folders separately in the nonrecursive MVP. Avoid scanning the original folder as if it were expected PASS data.

## Authorized next implementation when requested

Begin M01 only: deterministic discovery, folder selection and strict configuration validation. Follow the seven current rules and schema 1.0.0; do not reproduce older empty/category-limited draft rules. Keep pure logic independent of Autodesk imports and preserve compatibility with the target IronPython engine. Runtime engine compatibility still needs local confirmation.

Cloud may inspect file existence/size/hash, parse JSON/CSV and run relevant pure tests. Binary fixtures are real inputs for discovery and later local Revit execution. Their bytes do not permit a Cloud-only reader to certify Revit metadata. Do not install Revit or substitute simulated success for integration evidence.

## Required reporting

Report exact files changed and checks executed, expected/actual pure results, unimplemented scope and local acceptance steps. All real Revit integration results are currently NOT_RUN. Do not invent type counts, values, GUID inspection evidence or performance savings. Complete only the requested milestone and preserve meaningful milestone history.

The canonical GUID is `f19af914-3a22-451e-b58d-4f82c4903b87`; conflicting GUID is `2a34579b-a651-42e1-ba25-6deb7bf530f6`. Independent saved-family metadata verification and Timber GUID screenshot evidence remain pending. No current read-only auditor implementation exists.
