# Milestone-specific Local Validation

Instructions only; every P06 application scenario is NOT_RUN.
Record date, branch/SHA (or uncommitted diff), observed environment, fixture ID,
config/input revision, source/output hashes, expected/actual, status and evidence.
Separate USER_REPORTED, screenshot evidence, STATIC_CHECKED, PURE_TESTED and REVIT_TESTED.
Do not advance milestones without authorization.

## Reuse existing preparation

Do not repeat family acquisition, category inspection, language changes or P05
discovery/lifecycle tests. P05 screenshot 15 shows Revit 2024.3 and pyRevit
7.1.0.26319+1907:2712:2024.3.30: reuse that historical environment evidence.
A future P06 extension attachment still needs its own local check.

type_name_evidence.csv reuses three observed UI labels. Complete only missing
saved type facts and requested values needed by real CSV targets. Reuse any
complete inventory supplied later rather than inspect again. Timber GUID
evidence may be completed specifically if unavailable; future preflight must
also inspect actual metadata before writes.

All 11 RFA fixtures are immutable source data. Live write validation uses fresh
independent copies under ignored sample-models/02-working-families/ and a separate
outputs/<run-id>/ directory. Choose the working input root explicitly.
Never write to P05 or overwrite the P06 baseline/controlled fixtures.

## M01 - change contract and dry run

Prerequisites: implemented M01 and populated real input.
1. Resolve canonical definition and validate JSON/CSV.
2. Preview ADD/SET/NO_CHANGE/SKIP/CONFLICT with existing controlled working copies.
   ADD must occur once per family; assignments target exact actual types.
3. Check equal text, default preservation, explicit overwrite preview and family
   blocking when any target conflicts.
4. Check invalid input, missing targets, dry run and cancellation.
5. Confirm no Transaction, saves or output RFA and unchanged source hashes.
Evidence: T01-T14, T19, T23-T24 as applicable. Expected fixture assignments and
visible type labels alone are not standards-compliance PASS evidence.

## M02 - single-family addition and rollback

Prerequisites: accepted M01; missing-parameter working copy; all type values supplied.
1. Record initial global SharedParametersFilename without publishing personal paths.
2. Resolve canonical ExternalDefinition; add inside one Transaction.
3. Inspect actual GUID/Text/Type/Identity Data.
4. Use an authorized test-only local harness for exception-after-ADD; verify actual
   rollback, no output publication and restoration of global definition selection.
5. Close only tool-owned documents without saving sources; compare source hashes.
Adapters cover failure policy first, not real Autodesk rollback. Live failure
paths remain NOT_RUN until exercised. Evidence T15-T16, T25.

## M03 - values, independent save and verification

Prerequisites: accepted M02; two exact saved types and distinct desired text.
1. SET blank values. Preserve differing values under default policy.
2. Use separate explicitly configured overwrite run on disposable copies.
3. Save to a new destination; reopen and verify identity, metadata and values,
   including preservation of unlisted/existing values.
4. Use disposable generated output to create a destination collision.
5. Cover SaveAs/reopen exceptions and mismatches with adapters; record live API
   failures separately if exercised. Commit alone never implies successful output.
Originals must stay byte-identical; changed input/output hashes need not match.
Evidence T01-T05, T10, T17-T18, T25.

## M04 - batch recovery and idempotency

1. Use a disposable mixed input tree for valid/conflict/invalid cases.
2. Check family conflict isolation, deterministic order and reconciled terminal totals.
3. Inject partial failure with controlled adapters; preserve earlier verified results.
4. Cancel between files; retain earlier success and mark remaining targets CANCELLED.
5. Rerun on verified outputs as a new input root with explicit CSV path remapping.
   Expect NO_CHANGE and no output rewrites. Unchanged original inputs are not this test.
6. Stop on uncertain document ownership, failed close or uncertain rollback.
For five positive outputs, use five original-derived independent working copies
with complete values. Controlled Elbow and Timber deliberately conflict and are
not expected to become successful corrections. Evidence T20-T24, T27.

## M05 - re-audit integration (pending)

Use docs/P05_EXPORT_CONTRACT_v1.md without importing P05 modules.
Synthetic contract tables are allowed for pure tests, clearly labelled synthetic.
Real integration is blocked until P05 exports are locally verified, with matching
schema, standard version and target identities. Record original/output lineage;
do not fabricate before/after findings. T26 remains NOT_RUN for real integration.

## M06 - acceptance and checkpoint

After relevant milestones pass, reconcile all results, limits and preservation
evidence. Compare five positive families with equivalent manual work only when
an actual measurement exists. Do not count unresolved conflicts as fixes.
Prepare documentation/demo; commit, push and publication need separate authorization.
