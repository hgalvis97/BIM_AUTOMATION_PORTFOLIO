# Project 07 — Parametric Family Generator

Technical development plan, revised 2026-12-13.

## Objective and environment

Create seven new parametric residential cabinet types from a validated CSV using Autodesk Base Cabinet-Double Door as a seed. Use Revit 2024.3 with English UI, pyRevit 7.1, IronPython and Windows. Do not create geometry from scratch in the MVP or introduce CPython dependencies.

## Current milestone: M00 — Test environment preparation

This preparation milestone precedes implementation. Preserve the original from Project 05 and use independent copies inside Project 07. Inspect category, existing types, dimensional parameters, formulas and geometry. Record exact manually validated configurations, units, expected failures, screenshots and hashes.

Deliverables: pristine original and seed, saved flexing fixture, parameter mapping, seven valid and three invalid CSV rows, expected results, fixture manifest, configuration, evidence, README, CODEX_CLOUD_HANDOFF.md and REVIT_INTEGRATION.md.

Acceptance is tracked in docs/M00_ACCEPTANCE.md. User-reported manual results must be distinguished from screenshot evidence. All automation integration tests remain NOT_RUN until actual local execution of the implemented tool.

Selected fixture binaries are tracked for Cloud development. This supersedes the previous local-only binary policy. Private context and numbered Revit backups remain excluded. No original Project 05 files may be changed.

## Data and behavior

Input schema v1 uses type_name,width_mm,height_mm,depth_mm. CSV units are millimeters; Revit UI observations are recorded in inches, with 1 inch = 25.4 mm exactly. Preserve original decimal values.

Preflight the complete file before writes: exact header, positive finite lengths, unique valid new type names, seed parameter identity and editability, and validated configuration policy. A mixed catalog containing any invalid row must be rejected as a whole, creating zero types.

Use a whitelist of validated tuples rather than inferring every combination inside min/max bounds is supported. Preserve existing seed types. Resolve actual built-in identifiers locally and verify them before freezing API mappings; UI names alone do not prove enum identifiers.

## Implementation milestones — require separate approval

1. M01: Final runtime seed preflight and stable parameter identifier verification; no assumption that screenshots prove API editability.
2. M02: IronPython-compatible CSV parsing and full-file validation. Pure tests may run outside Revit.
3. M03: Transactional new type creation with FamilyManager; convert millimeters to internal units, regenerate, reread values and roll back on critical failures.
4. M04: SaveAs to a separate output, reopen and verify values, warnings and geometry; seed hash unchanged.
5. M05: Load a generated copy into a disposable RVT and place representative types without silently overwriting loaded families.
6. M06: Document actual results, benchmark only measured operations, and prepare an authorized release.

Build and verification are separate statuses. No implementation milestone starts automatically after M00.

## Architecture proposal

Keep the future pyRevit entrypoint under src/FamilyGeneratorTools.extension/ and reusable modules under its lib directory. Separate catalog validation, seed inspection, transactional generation and output verification. No automation source exists in M00.

Configuration lives in config/, catalogs in examples/, expected results in tests/, evidence in screenshots/, hashes in fixtures/, local write outputs in outputs/.

## Integration acceptance

- Seven new unique types from the valid catalog; existing seed types preserved.
- Three invalid rows rejected in preflight; the combined catalog produces no changes.
- Missing, instance, formula-controlled, non-length or read-only parameters produce explicit failures.
- Induced generation failure rolls back all new types.
- Saved/reopened dimensions match requests within the documented tolerance.
- Original and seed hashes remain unchanged.
- No claims of successful Revit execution based on static checks or Cloud tests.

See REVIT_INTEGRATION.md for procedures and expected_results.csv for test states.

## Source control

Use feature/07-parametric-family-generator from common main baseline eff18a9. Preserve unrelated worktrees. Limit all changes to Project 07. Stage only selected technical resources after M00 completion and report their paths, sizes and pending validations. Proposed commit: test: establish parametric cabinet seed and generation fixtures. Commit and publication require explicit approval.

## M00 scope adjustment

On 2026-12-13 the user reduced the valid catalog target from ten to seven confirmed configurations. All future generation counts are seven new types; the ten preexisting seed types are still preserved. Manual validity is user-reported, not an automation test result. Full warning history was not recorded. M00 is closed by user approval on 2026-12-13; implementation requires separate approval.
