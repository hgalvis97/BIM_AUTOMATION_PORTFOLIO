# Test Environment and Preparation Record

Updated 2026-12-13. TEST_PREPARATION_ONLY; automation not implemented.

## Environment

Target: Revit 2024.3, English UI, pyRevit 7.1, IronPython, Windows, VS Code.
P05 screenshot 15 already shows Revit 2024.3 and pyRevit
7.1.0.26319+1907:2712:2024.3.30. Reuse this historical evidence; future P06
attachment and application execution are NOT_RUN. No installations, repeated
family inspection or Revit writes occurred during preparation.

Branch feature/06-family-parameter-manager; main baseline eff18a9.
Independent project06 worktree. No staging, commit, push, merge or P05 edits.

## Fixture record

tests/fixture_manifest.csv contains 13 resources:
- P06-O01..O05: preserved original RFA copies.
- P06-D01..D02: canonical/conflicting Shared Parameter TXT.
- P06-F01..F05: independent copies of P05 controlled RFA.
- P06-F06: independent intentionally invalid 166-byte text RFA.

Reused conditions: Door nonblank reference; Window missing parameter;
Cabinet empty value; Elbow Instance scope conflict; Timber GUID conflict.
These are user-prepared conditions, not P06 tool acceptance results.
New copies matched source hashes and the P05 manifest; source hashes were
rechecked after copying. Existing seven resources were rechecked against the
P06 manifest. Hashes establish byte identity, not metadata or model validity.

Canonical GUID: f19af914-3a22-451e-b58d-4f82c4903b87.
Conflict GUID: 2a34579b-a651-42e1-ba25-6deb7bf530f6.
Definition files retain UTF-16 LE/BOM and exact bytes.
The initial cabinet read lock was resolved by the user closing working families;
copying then succeeded without saving or changing a source.

## Safety and tracking

Treat all 11 RFA as immutable baseline fixtures. Future local write tests create
fresh copies under ignored sample-models/02-working-families/ with a separate
outputs/<run-id>/ root. Do not modify Project 05 or write to preserved P06 fixtures.
Exact Git exceptions allow 11 RFA only; backups, other RFA, working copies,
journals, temporary files and outputs remain ignored. .gitattributes disables
text/EOL conversion on RFA and definition TXT, including the invalid text RFA.
No force-add or staging occurred. Recreate empty ignored folders on fresh checkout.
Private root AGENTS.md remains locally excluded.

## Input readiness and precise missing facts

config/change_rules.json is configuration data, not working functionality.
overwrite_existing=false and dry_run=true. config/type_values.csv has header only:
NOT READY for real execution. Synthetic CSV names are nonexistent adapter inputs.

tests/type_name_evidence.csv records only observed screenshot labels:
Door 24" x 80", Window 24" x 36", Cabinet 36".
They are UI evidence, not complete saved inventories. Elbow Standard was reported,
so it is not promoted to verified input. No Timber type name is invented.

User input still needed:
1. Complete exact saved type list and desired nonblank code for every Window type
   used in the ADD scenario. Reuse any existing complete inventory.
2. Chosen blank Cabinet type and its desired code; use the existing 36" evidence
   if it is confirmed to be the saved target rather than re-inspect all types.
3. Door target type/current value for equal-value testing and an explicit different
   desired value for preserve/overwrite. DOOR-INT-2480 is one screenshot value,
   not an approved new write value.
4. Two existing saved type names and distinct desired codes for multi-type testing.
5. Only the missing Timber GUID evidence if unavailable; future preflight will
   verify metadata automatically. Real conflict rows also need actual target names.
6. For eventual five-positive acceptance, full type/value coverage for all five
   original-derived inputs, including those not needed for early milestones.

No repeat acquisition, category inspection, language setup or P05 lifecycle tests.
No physical failure fixtures or family modifications are needed now.
Before live P06 runs, confirm its extension loads and use disposable working copies.
Rollback and SaveAs verification are later tool integration tests, not repeated inspection.

## Expected results and integration

All application actual_status entries in tests/expected_results.csv are NOT_RUN.
See tests/ADAPTER_SCENARIOS.md and tests/LOCAL_VALIDATION.md.
Five-positive acceptance uses original-derived working copies; the controlled
mixed batch deliberately contains unresolved conflicts.
docs/P05_EXPORT_CONTRACT_v1.md is a self-contained contract snapshot only.
M05 real integration remains pending locally verified exports; synthetic contract
data must never be presented as actual audit evidence.
