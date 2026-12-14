# Synthetic acceptance oracle

Actual comparator execution: NOT_RUN.

Reference: 19 PASS expected.
Target: 11 PASS, 1 MISSING, 4 MISMATCH, 1 EXTRA, 1 NOT_EVALUATED expected.
- Floor plan scale 100 -> 200: MISMATCH.
- Construction template absent: MISSING presence only.
- Coordination 3D unchanged: PASS.
- Extra plan template: EXTRA presence.
- Door filter categories Doors -> Windows: MISMATCH.
- Wall rule unsupported/null: NOT_EVALUATED; independent fields PASS.
- Shared binding instance -> type, Walls category removed: two MISMATCH.

expected_results.csv is the complete row oracle. Match document/kind/key/rule/result,
not messages/run IDs. Do not generate expected results from the implementation under test.
Cloud must add meaningful cases for wrong GUID with same name, filter renaming, wrong
view type, missing filters/parameters, partial/error extraction, uncontrolled properties,
duplicate members/keys, invalid identities/versions, zero denominator, deterministic runs,
and CSV quotes/newlines/Unicode/formula-like strings.
