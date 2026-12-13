# Local Revit integration

## Environment and current status

Autodesk Revit 2024.3, English UI, Windows, pyRevit 7.1, IronPython. No automation tool exists yet. Every automation integration case is NOT_RUN. Manual Family Editor observations are tracked separately in tests/manual_observations.csv.

Codex Cloud cannot run Revit or certify these integration results. Do not install Revit there or substitute mock results for actual execution.

## Manual preparation already performed

Open the disposable flexing copy, inspect Family Types and Parameter Properties, create new test types, change one dimension independently and inspect regeneration. Screenshots document selected cases; user-reported validations are separately attributed. Do not repeat every manual test solely for documentation unless evidence is missing or a failure needs investigation.

## Future runtime preflight

1. Verify manifest hashes and copy the pristine seed to a temporary local working directory.
2. Open the copy in Revit 2024.3. Confirm category, family type count and actual parameter IDs.
3. Resolve Width, Height and Depth as built-in type Length parameters; reject missing, duplicate, formula-controlled or read-only parameters. Freeze proven API identifiers in the mapping only after local verification.
4. Confirm parser units and conversion. Retain toe dimensions, materials and existing seed types.
5. Inspect warnings before and after each operation; record exact messages. A successful setter alone is not geometric acceptance.

## Future integration cases — all NOT_RUN

- Valid catalog: create seven unique new types while retaining all existing types. Use transactions, regenerate and reread all requested values.
- Invalid and mixed catalogs: complete-file preflight rejection before any writes; zero new types.
- Failure injection on a disposable copy: fail after one creation and verify rollback removes all new types.
- SaveAs to outputs/ with a new name; reopen and compare requested vs actual dimensions within 0.1 mm.
- Inspect generated cases in plan, elevation and 3D; compare toe geometry, doors, handles and carcass; capture failures/warnings.
- Verify original/seed SHA-256 unchanged.
- Create a new disposable RVT using an available local template, load generated output and place representative types. Record template and placement conditions. Test name conflict without silent replacement.

## Result records

Record date, Revit/pyRevit versions, branch and commit, seed/catalog hashes, case ID, expected vs actual result, status, warnings and evidence paths. Distinguish STATIC_CHECKED, PURE_TESTED, USER_REPORTED_VALID and REVIT_TESTED. No code or API integration case becomes PASS based on manual screenshots.
