# Residential test environment

Preparation update: 2026-12-15.
State: reference/target files saved and closed; manual configuration reported complete.
Auditor implementation is absent from this local worktree. Revit integration: NOT_RUN.
This completes the recorded manual preparation steps, not project acceptance.

## Models and baseline

sample-models/reference.rvt and target.rvt are independent local fixtures.
Current sizes/hashes are in tests/fixture_manifest.csv.
The user saved and closed the target after six requested deviations.
Hashes establish file identity, not internal settings.
The reference hash was unchanged across the target-editing checks.

Reference was created from DefaultMetric.rte. Earlier screenshots showed Level 1=0 mm and
Level 2=2800 mm. Interior/exterior wall types were reported, but final geometry/type settings
are optional and have not been independently inspected.

## Reference configuration

| Component | Required settings | Evidence |
|---|---|---|
| RES_ARCH_Floor_Plan | FloorPlan; scale 100; Medium; controlled scale/detail | Screenshot confirms name, scale/detail and Include |
| RES_ARCH_Construction_Plan | FloorPlan; scale 50; Fine; controlled scale/detail | User confirmation |
| RES_COORD_3D | ThreeD; Fine; Coordination discipline | User confirmation |
| RES_Doors_QA | Doors; Comments equals REVIEW | Setup screenshot in chat plus user completion |
| RES_Walls_Exterior | Walls; Comments equals EXT | Packaged screenshot confirms category/rule |
| Portfolio_ContentCode | Shared Text; Instance; Doors and Walls; Identity Data | Definition file, binding screenshot, user confirms Doors |

Parameter GUID: f19af914-3a22-451e-b58d-4f82c4903b87.
Definition group: Portfolio_Standards (shared parameter file).
Project parameter group: Identity Data (binding UI); these groups are different concepts.
config/shared_parameters.txt is a byte-identical copy of Project 05's definition.
The Project 05 source was not edited. The synthetic GUID remains solely in synthetic tests.

The binding screenshot shows Walls, Instance, Text and Identity Data; Doors is offscreen
and confirmed by the user. It does not independently prove that no other category is bound.
View discipline is manually recorded but outside automated v1 comparison.
Graphics overrides and filter/template associations were not configured or verified;
they are outside the current MVP, not acceptance blockers.

## Six target deviations

| ID | Component | Reference | Target | Expected |
|---|---|---|---|---|
| D01 | RES_ARCH_Construction_Plan | Present | Deleted | MISSING presence |
| D02 | RES_ARCH_Floor_Plan scale | 100 | 200; Include retained | MISMATCH properties.scale |
| D03 | RES_Doors_QA rule | Comments equals REVIEW | Comments equals CHECK | MISMATCH rule |
| D04 | RES_Walls_Exterior | Present | Deleted | MISSING presence |
| D05 | Portfolio_ContentCode categories | Doors and Walls | Doors only; Instance/Text retained | MISMATCH categories |
| D06 | Additional template | Absent | RES_EXTRA_3D copied from RES_COORD_3D | EXTRA presence |

RES_COORD_3D remains unchanged as a required PASS case.
All six changes are MANUAL_REPORTED, not independently extracted or API-tested.
Target deviation screenshots have not been supplied.

## Expected matrix and real configuration

config/revit_template_standard.json uses MANUAL_REPORTED provenance and the actual shared GUID.
It is a candidate manually prepared baseline, not REVIT_VERIFIED.
tests/revit_expected_results.csv contains 35 scoped rows, all actual_status=NOT_RUN:
reference 19 required PASS; target 10 PASS, 2 MISSING, 3 MISMATCH and 1 deliberate EXTRA.
These counts exclude other default template/filter/parameter extras inherited from Revit.
The comparator must still report those extras. Validate real results against the listed
rows as a scoped subset; do not require exactly 35 total real findings or suppress extras.
Synthetic fixtures remain unchanged and have their own exact 37-row oracle.

## Remaining gates

1. Review settings not fully captured: construction/3D controls, complete parameter category
   list and target deviations. Upgrade provenance only when independently reconciled.
2. Publish this preparation update after approval so Cloud receives the latest models/config.
3. Obtain the authorized Cloud implementation; verify its branch/commit before integration.
4. Execute REVIT_INTEGRATION.md on disposable copies, record actual results and source hashes.
5. Project 09 reuses finalized immutable baseline/target/config/expected findings; its write
   copies, conflicts, rollback, idempotency and re-auditing are separate acceptance work.

Two floor types and additional residential loadable families remain optional.
Backups/journals/private context remain excluded. Manifest must be regenerated if any
fixture byte changes; save and close models before hashing.
