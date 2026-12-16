# Project 07 | Implementation and local review

For current usage and acceptance, read [CURRENT_STATUS.md](CURRENT_STATUS.md). The sections below remain the milestone study guide.

Start here for the implementation on top of M00 commit `643873d`.
README.md and REVIT_INTEGRATION.md now describe the delivery. The Cloud handoff remains a preparation snapshot. See docs/CONFIGURATION.md for documentation hash history. The implementation lives in `src/FamilyGeneratorTools.extension`.
The [M00 case matrix](tests/expected_results.csv) records the initial baseline. See [local M03 results](VERIFICATION.md#local-m03-validation--2026-12-14) for the rollback and batch trials.
Run local checks in order. Use a fresh disposable document for each trial.

## Installation and review workflow

1. Use a short writable checkout path on Windows. Use Revit 2024.3 with
   English UI, pyRevit 7.1 and its IronPython engine. Add the full path to
   this project's **src** directory in pyRevit's custom extension folders.
   Keep the full project together. Reload pyRevit with a disposable project
   open. Find **VDC > Content Tools > Parametric Family Generator**.
2. Study the checkpoints with `git log --reverse --oneline 643873d..HEAD`.
   From the repository root, use e.g. `git worktree add --detach ../p07-m02 e5c898c`.
   Register only one copy of the extension. Restart Revit between versions
   to clear imported modules. Keep this guide open from M06. Earlier commits
   expose only the actions available at that stage.
3. Run `python -m unittest discover -s tests -v` from the project directory
   with CPython 3.12. It uses synthetic API objects and real catalog files.
   Run `ipy tests/ironpython_check.py` from M04 onward without optimization.
   For M06 use `python tests/check_api.py "path/to/RevitAPI.xml"` against the
   2024.3 SDK reference. No command starts Revit.
4. Keep evidence outside versioned inputs. For every case record date,
   branch, commit, Revit build, language, pyRevit/engine version, run ID,
   fixture and catalog hashes, expected and actual behavior, warnings,
   outcome, screenshot paths and any issue. Save captures as
   `07-mNN-case-view.png` in a local evidence directory. Log findings
   separately from the frozen M00 records. Never approve a run solely
   from its CSV or screenshots.

## M00 · manual preparation · 643873d

- Study [acceptance](docs/M00_ACCEPTANCE.md), [seed](docs/SEED_FAMILY.md),
  [observations](tests/manual_observations.csv), [screenshots](screenshots/README.md)
  and config/*.json. The Family Editor observations cover selected
  dimensions, Family Types and Parameter Properties. No API execution.
- Check the seven user-reported cases against 25.4 mm per inch and
  distinguish the three input errors from geometry failures. The 42-inch
  proposal is excluded even though a seed type with that name exists.
- Run `Get-ChildItem sample-models -Recurse -Filter *.rfa | Get-FileHash -Algorithm SHA256`.
  Compare all three results to the manifest. Keep the original, seed and
  flexing snapshot closed. Inspect a disposable copy in Family Editor only
  if resolving a discrepancy. Expect Casework and ten seed types.
- Record hashes and any missing evidence. The 12 screenshots do not cover
  every accepted tuple or prove the absence of warnings.

## M01 · seed preflight · 1988176 · INT-04/08

- Read script.py, lib/p07_files.py and lib/p07_seed.py. **Inspect seed**
  verifies all three RFA hashes and three configuration files, opens an
  independent copy with Application.OpenDocumentFile and closes without
  saving. Document.OwnerFamily and FamilyManager.Types establish category
  and exact inventory. The 36-inch type must read 914.4 × 876.3 × 609.6 mm.
- FamilyParameter.Definition.Name selects a unique English candidate.
  InternalDefinition.BuiltInParameter, ParameterUtils, FamilyManager.GetParameter,
  ElementId.Value and LabelUtils must agree. Inspect numerical IDs, enum
  names and ForgeTypeId strings in manifest.json and cross-check using
  RevitLookup on a separate copy. Confirm type scope, double storage,
  SpecTypeId.Length, no formula, no reporting and writable status.
  Expected result is SEED_CHECKED. Record the identifiers alongside the
  seed hash. Keep the M00 mapping unchanged pending reviewed local evidence.
- INT-04 negative test on a disposable copy in a temporary pyRevit test
  harness only. With the modified family active call
  `p07_seed.inspect(revit.doc, {'warnings': []})` after replacing a target
  with an incompatible parameter where possible. For protected built-ins
  use a scratch family with matching inventory or call identify directly
  on a custom instance/formula parameter. Record which guard failed.
  Expect explicit rejection before a transaction. Never weaken the hash
  check to run this test. Capture the failure and parameter properties.

## M02 · input validation · e5c898c · INT-02/03

- Read lib/p07_catalog.py, lib/p07_ui.py, [contract](docs/CSV_DATA_CONTRACT.md)
  and tests/test_catalog.py. Run **Preview CSV** with each file in examples/.
  CSV v1 is UTF-8 without BOM, LF, comma separated, exact four-column
  header and decimal millimeters. Names are labels with prefix CAB_P07_.
  Decimal normalization avoids rounding an unsupported tuple into the
  whitelist. DB.NamingUtils.IsValidName supplements pure checks in Revit.
- Expect seven rows for valid. Invalid and mixed both fail as a whole.
  Inspect line numbers and NON_POSITIVE_DIMENSION twice and INVALID_NUMBER
  once. Also try a duplicate, missing column, NaN and a non-whitelisted
  combination in separate local files. Expect zero writes to a model.
  Capture the preview and failure diagnostics. No RFA is opened by preview.
  M04 adds the CSV report including separate row and batch status.

## M03 · generation and rollback · 8bf2d63 · INT-01/05

- Study lib/p07_generate.py and lib/p07_transaction.py. Try **Trial on copy**
  with the header and two approved rows first. Select **Rollback after first
  type**. The probe raises a controlled exception after the first readback,
  rolls back the Transaction, then checks the ten originals and preserved
  values. Expect ROLLBACK_CHECKED, ROLLED_BACK and no saved output.
- Repeat with **Check all types**, first two and then all seven. Each
  FamilyManager.NewType starts from the 36-inch CurrentType. Only the three
  resolved lengths receive Set calls. UnitUtils converts mm to internal
  units. Document.Regenerate and FamilyType.AsDouble check each result.
  The batch is checked before and after commit, including original
  dimensions, toe values and material IDs. Expect BATCH_CHECKED, COMMITTED
  and seven in-transaction readings. This trial discards the copy.
- IFailuresPreprocessor vetoes commit on any failure message, including
  warnings. A real regeneration exception aborts the transaction without
  inspecting the damaged model. Collect the transaction status, exact
  messages, before/after inventory and screenshots of both trial outcomes.

## M04 · save and reopen · a40a344 · INT-01/02/03/06/08

- Study lib/p07_output.py, verify in p07_generate.py and report in
  p07_files.py. Use **Generate RFA** on the invalid and mixed catalogs.
  Expect FAILED, no transaction, no RFA and no generated types. Cancel a
  valid preview and verify CANCELLED. Then confirm the full valid catalog.
- Document.SaveAs forbids overwrite in a unique run directory after commit.
  Document.Close(False) and Application.OpenDocumentFile precede independent
  readback. Expect VALUES_VERIFIED, 17 total types, seven new, each absolute
  error ≤ 0.1 mm, unchanged inputs and no warnings. Compare the output
  hash with Get-FileHash. Repeat M00 hashes after generation. For a save
  failure in a disposable debug session, create a placeholder at the
  candidate path before the existence guard. Expect FAILED and no overwrite.
- Open the verified output in Family Editor without saving. Apply every
  generated type. Measure width, height and depth in plan and elevation.
  Inspect toe, doors, handles, materials, carcass, intersections, constraints
  and warnings in 3D. Capture each type's values and views, including
  the narrowest, shallowest and widest. Visual acceptance is manual.
  Stop on any discrepancy. Close the family before M05.
- Preserve the manifest, report and output hash. A rejected output may
  remain after SaveAs or filesystem failure. Rollback cannot undo a file
  write. Treat any file lacking a successful manifest as unusable.

## M05 · loading and placement · 3e70cb4 · INT-07

- Read lib/p07_place.py. Create a new unsaved, local, non-workshared RVT
  from an available architectural template and activate a floor plan.
  Record the template and level. Choose **Load and place sample** and
  select the reviewed P07_Cabinet.rfa under outputs/. Confirm only in
  that disposable project. The placement action requires the full M00
  sample with matching names, dimensions, hashes and successful manifest.
- Document.LoadFamily uses a file path, IFamilyLoadOptions and an out
  Family inside a destination transaction. Both replacement callbacks
  decline conflicts. Family.GetFamilySymbolIds must yield the expected
  inventory. Verify all seven loaded lengths via Element.GetParameter.
  Only OneLevelBased unhosted Casework is supported. Unsupported hosting
  must roll back and be investigated locally.
- Expect PLACED and three FamilyInstances for MAN-02, MAN-06 and MAN-07
  at 2500 mm intervals along X from the origin on the active level.
  Inspect FamilySymbol.Activate, NewFamilyInstance and bounding boxes.
  Measure the instances. A nonempty bounding box cannot certify shape.
  Capture Project Browser, plan, dimensions, elevation, 3D and instance IDs.
- Repeat on that RVT. Expect conflict rejection, unchanged symbols and
  still three instances. Capture the error. Close without saving. If the
  transaction committed but report writing failed, discard the RVT.

## M06 · reproducibility and release · final commit

- Study tests/check_api.py, tests/ironpython_check.py, tests/test_*.py
  and [verification results](VERIFICATION.md). Re-run the standalone
  checks then all eight local cases. Review the M01–M05 classes against
  the installed RevitAPI.xml. No additional model edits in M06.
- Reconcile seven generated names, 21 requested/reopened pairs, maximum
  absolute error per axis, three invalid inputs, zero mixed writes,
  ten retained types and unchanged hashes. Benchmark the same seven cases
  manually and by CSV on the same machine. Time setup, operation and review
  separately. No runtime duration or savings have been measured in Cloud.
- Collect test logs, case matrix, warning history, screenshots and a short
  CSV-to-family-to-project demo. Sanitize paths and obtain release approval.
  Publication, benchmark and Revit acceptance remain pending.
