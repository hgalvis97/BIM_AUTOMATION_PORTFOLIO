# Working on BIM Smart QA Auditor

These instructions apply to Project 04. Start with the [README](README.md) for setup, then read the [technical handoff](docs/HANDOFF.md) and [validation log](docs/VALIDATION_LOG.md). The [master guide](docs/MASTER_GUIDE.md) records the initial plan. Follow current code and later decisions when they differ from that plan.

## Development workflow

1. Check `git status --short` and `git branch --show-current` to identify existing work. Keep changes scoped to Project 04 unless the maintainer asks for other edits. The maintainer validates the live Revit workflow and makes the Git commits. Provide scoped Git commands when handing off changes.
2. Trace the requested behavior through the entry point and modules listed in the handoff. Reproduce a specific failure with a fixture when practical. Use Windows, Revit 2024.3, pyRevit 7.1 and IronPython 2.7 compatible code. Use .NET APIs already available in this environment.
3. Run the relevant local checks when behavior changes. From the repository root, run `powershell.exe -NoProfile -ExecutionPolicy Bypass -File .\04-bim-smart-qa\tests\run_ironpython_checks.ps1`. These checks use simulated Revit objects and can run with Revit closed. A user run in Revit is the evidence for live navigation, dialogs and API behavior.
4. Give the maintainer a short Revit reproduction with the model selection, expected output and any evidence to capture. Update the README when user-facing behavior changes and record fixture, Revit and export evidence separately in `docs/VALIDATION_LOG.md`.

## Contracts to preserve

- Keep the audit read-only. Revit element navigation may select and show elements. Revit model changes belong to manual test setup in a separate model copy.
- Resolve categories and parameters by Revit IDs. Share discovery and extraction eligibility and preserve native 64-bit element IDs across report links and CSV. Limit audits to the selected host categories.
- Preserve built-in rule IDs and CSV v1 column names and order. Keep `NOT_EVALUATED` and `SKIPPED` distinct from `PASS`. Maintain category-scoped duplicate Mark detection and account for incomplete extraction or reads when reporting uniqueness.
- Keep profiles declarative. Validate rule IDs, categories, schema versions and prerequisites before scanning parameters. Require stable parameter identities and explicit applicability for any new policy.
- Escape model text in HTML and protect spreadsheet cells that can be treated as formulas. Keep all returned findings available for CSV even when the report shows a preview. Preserve cancellation, incomplete-export confirmation and failure-safe writes.
- Store selected sample-model exports under `evidence/exports/` and screenshots under `screenshots/`. Keep Revit sample files and incidental exports out of Git. Record observed outcomes and link the actual evidence.
