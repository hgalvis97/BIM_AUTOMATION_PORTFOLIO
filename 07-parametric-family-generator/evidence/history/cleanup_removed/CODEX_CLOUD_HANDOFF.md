# Codex Cloud handoff — Project 07

## Status and boundaries

M00 is CLOSED with user-approved reduced scope: seven valid configurations and three invalid inputs. No automation source is implemented. Automation Revit integration: NOT_RUN. Do not begin implementation until explicit milestone approval.

Branch: feature/07-parametric-family-generator. Common baseline: eff18a9e51e9cf2c93b51d16c688ef74e699e1bc (main). This checkout was not branched from Project 05. Work only inside 07-parametric-family-generator/. Do not modify shared files or other projects.

## Use case

Generate new residential cabinet types from a CSV using the pristine Base Cabinet-Double Door seed. Do not create geometry from scratch. Runtime: Revit 2024.3, English UI, pyRevit 7.1, IronPython, Windows.

Read PLAN.md, docs/SEED_FAMILY.md, docs/CSV_DATA_CONTRACT.md and config/seed_mapping.json before approved development. Selected binary resources are intentionally tracked and must remain byte-for-byte intact.

## Resources and assumptions

- Original reference and pristine seed are identical, SHA-256 recorded in fixtures/manifest.json.
- Saved manual flexing family is disposable evidence, not the generator seed.
- Width/Height/Depth are UI-confirmed built-in type Length parameters with empty observed Formula cells.
- Actual stable API enum/ID mapping still needs local preflight; do not invent verified identifiers.
- Ten existing seed types must be preserved; use new CAB_P07_ names.
- CSV dimensions are millimeters; original observations use inches.
- Only discrete confirmed tuples are allowed initially; do not infer safe ranges.
- Invalid/mixed catalogs must fail whole-file preflight without creating any types.
- No integration RVT is supplied; prepare a disposable one locally in the future placement milestone.

## Validation boundaries

Cloud may run approved pure/static checks and develop IronPython-compatible code after approval. It cannot verify Revit regeneration, warnings, transactions, family loading or placement. Keep these NOT_RUN until local evidence exists.

See tests/expected_results.csv and REVIT_INTEGRATION.md. Manual screenshot and user-reported outcomes do not prove API integration.

## Remaining validations

Manual validity is user-reported; screenshots cover selected cases, not every numerical tuple. Full warning history was not recorded. Actual stable API identifiers, all saved types, save/reopen behavior and automation remain locally unverified. Create the disposable RVT in the future placement milestone. Do not commit or publish without approval.

Proposed commit: test: establish parametric cabinet seed and generation fixtures.

## Chief agent decision brief

M00 closure was explicitly authorized by the user on 2026-12-13 after accepting seven valid configurations instead of ten. Three invalid input fixtures are retained. Preparation is ready for a chief-agent review of Cloud implementation readiness, subject to the disclosed local integration limitations.

### Exact accepted tuples (Width x Height x Depth, inches)

| New CSV type | Width | Height | Depth |
|---|---:|---:|---:|
| CAB_P07_W36_H34p5_D24 | 36 | 34.5 | 24 |
| CAB_P07_W24_H34p5_D24 | 24 | 34.5 | 24 |
| CAB_P07_W30_H34p5_D24 | 30 | 34.5 | 24 |
| CAB_P07_W36_H30_D24 | 36 | 30 | 24 |
| CAB_P07_W36_H34p5_D18 | 36 | 34.5 | 18 |
| CAB_P07_W30_H30_D18 | 30 | 30 | 18 |
| CAB_P07_W48_H30_D24 | 48 | 30 | 24 |

The valid CSV contains the equivalent millimeter values. These seven combinations are accepted on the user's manual validation report; screenshot coverage is partial. The 42 inch candidate was omitted. Warning history was not recorded as a complete audit.

### Files and provenance

The package includes three selected RFA files, twelve exact screenshot copies, parameter mapping, project configuration, a discrete tuple whitelist, valid/invalid/mixed catalogs, row expectations, manual observations, integration expected results, fixture hashes, the revised technical plan, README and local integration instructions. docs/STAGED_INVENTORY.md lists paths and sizes; fixtures/manifest.json supplies SHA-256 hashes.

Original and seed are identical at 487424 bytes each, SHA-256 A0EE6FDCF502439E1FE803654337C7C8681C5EB0A0097626C9FAFE61D6F322B5.
The saved manual flexing fixture is 819200 bytes, SHA-256 0D2DCFCF648DF9A76A650188C28807EB557B5F775567E21E6CE29414D62A41CE.

### Go / hold assessment

- Ready to review: technical input fixtures and contracts are prepared, tracked by explicit project-only exceptions, with exact binary bytes preserved.
- Remote availability hold: no commit or push was authorized. A local stage is not accessible to a remote Cloud job. Approve and perform commit/push before launching a remote task; confirm the target remote branch includes the resulting commit and all selected fixtures.
- Runtime work to retain: stable API parameter identifiers and actual setter behavior, all seven saved/reopened configurations, warning review, transaction rollback, output save, load and placement remain locally unverified.
- The runtime items are future implementation/integration acceptance, not simulated M00 successes.
- Chief review does not itself authorize code changes or publication.

### Suggested future Cloud task scope

After publication and explicit implementation approval, use the assigned branch and read this handoff plus PLAN.md. Implement only the approved next milestone inside Project 07, using IronPython-compatible code. Start with catalog validation and seed-preflight scaffolding against these fixtures; do not claim Revit runtime validation. Do not modify original/seed binaries. Report exact pure/static checks and remaining local Revit cases. Do not automatically advance milestones, commit, push or merge without authorization.

### Validation performed for this preparation

Lightweight preparation checks cover JSON/CSV structure and consistent counts, exact unit conversion, unique new names, fixture hashes, backup/private exclusions, binary Git attributes, staged binary identity and staged path scope. Actual results are summarized in docs/PREPARATION_CHECKS.md after checks run. No automation tool was executed.
