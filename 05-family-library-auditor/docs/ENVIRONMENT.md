# Environment baseline

Recorded: 2026-12-11 (America/New_York).

Repository: `hgalvis97/BIM_AUTOMATION_PORTFOLIO`.
Base commit: `d905e09dfa965e478b2670abbf33b547209ac11a`.
Project branch: `feature/05-family-library-auditor`.

| Component | Target | Observed evidence | Verification |
|---|---|---|---|
| OS | Windows | Local PowerShell workspace | Observed |
| Revit | 2024.3, English UI | Revit 2024 executable exists; ProductVersion `20250516_1515(x64)`; English UI visible in preparation screenshot | Exact update NOT VERIFIED; English UI observed in supplied screenshot |
| pyRevit | 7.1 | `pyrevit env` reports clone `master`, version `7.1.0.26319+1907` | Clone observed; attachment NOT VERIFIED |
| Runtime | IronPython | Not inspected inside Revit | NOT VERIFIED |
| Editor | VS Code | Not inspected | NOT VERIFIED |
| Source control | Git / GitHub | Successful pushes of `main` and project branch | Remote read and write verified |

`pyrevit env` partially completed, then returned `Requested registry access is not allowed` while reading attachments. This does not establish an active Revit attachment or engine. The executable version is recorded verbatim; it is not interpreted as proof of Revit 2024.3.

## Local content paths

- `sample-models/01-original-families/`: five existing source RFA files; preserve unchanged.
- `sample-models/02-controlled-test-families/`: five existing working copies; do not overwrite them.
- `outputs/`: future local reports.

Source and output paths are relative to the project folder. RFA files, generated reports and private planning documents are ignored. Empty local content/output folders are recreated when needed; Git does not track them.

## Revit verification still required

1. Record the release and build from Revit About and the actual UI language.
2. Record pyRevit attachment and IronPython engine from inside Revit.
3. Open only a working copy, confirm it is compatible without upgrade, and record its actual category and family types.
4. Confirm the shared parameter file loads and its identity, type binding and values in Family Types.
5. Hash working copies only when the user has finished and closed them. The user confirmed the controlled door was open for editing; its lock is expected and it was left untouched.

No Revit UI actions, document upgrades, family saves, installations or extension attachments were performed for this commit.

## Reconciled preparation context

See [test-environment.md](test-environment.md) for acquisition steps, the change from Spanish to English, reported family characteristics and the agreed fixture assignments. Preparation observations supplied by the user are distinct from independent inspection of the saved RFA files and from automated auditor acceptance.

## Current M00 snapshot

The user subsequently closed the working families. All eleven selected fixture hashes are now recorded in [tests/fixture_manifest.csv](../tests/fixture_manifest.csv); earlier door lock notes describe the historical snapshot. Manually prepared conditions are documented in [test-environment.md](test-environment.md); independent saved-file/API verification remains pending.
