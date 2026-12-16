# Parametric Family Generator user guide

## Purpose and supported environment

Generate residential cabinet family types from an existing parametric seed.
The tool edits type dimensions and reuses the seed's geometry and constraints.

Use Autodesk Revit 2024.3, English UI, pyRevit 7.1 and IronPython on Windows.
The tested local Revit build is 24.3.30.11. Only unhosted OneLevelBased
Casework is supported for sample placement. Other Revit versions and arbitrary
seed families have not been qualified.

## Installation

Keep the complete Project 07 directory together. In pyRevit settings, add
the project's src directory to custom extension search paths. Reload pyRevit.
The button appears under VDC > Content Tools > Parametric Family Generator.
Register one copy of the extension to avoid ambiguous commands.

The seed, mapping and whitelist are loaded relative to the extension.
Moving only the pushbutton folder will break input discovery.
A document must be open before invoking the command.
Use a fresh unsaved disposable project with a floor plan for placement.

## Input contract

The exact CSV header is type_name,width_mm,height_mm,depth_mm.
Use UTF-8 without BOM, comma separators, decimal points and LF line endings.
Dimensions are millimeters. One inch equals 25.4 mm. New names must use
CAB_P07_, be unique and not conflict with existing types.

Only the seven complete tuples in config/validated_configurations.json
are accepted. Individual dimensional bounds do not define a continuous
supported range. See docs/CSV_DATA_CONTRACT.md for the v1 contract.
examples/catalog_valid.csv contains seven accepted rows. The invalid file
contains three deliberate errors. The mixed file contains all ten rows
and must be rejected in full before writes.

## Actions

| Action | Use | Expected successful result |
|---|---|---|
| Inspect seed | Verify hashes, category, type inventory, parameter identities and baseline | SEED_CHECKED |
| Preview CSV | Validate and display the entire catalog without opening an RFA | CATALOG_CHECKED |
| Trial on copy | Exercise creation on a disposable copy | BATCH_CHECKED or ROLLBACK_CHECKED |
| Generate RFA | Generate, save a separate RFA, reopen and verify dimensions | VALUES_VERIFIED |
| Load and place sample | Load a verified full sample and place three representatives | PLACED |

For a trial choose Rollback after first type or Check all types. No trial
RFA is retained. Both operations write a report under outputs/p07_*/.

For Generate RFA choose the valid catalog and approve the preview.
The tool creates P07_Cabinet.rfa in a unique run directory and never
overwrites the seed. A successful report verifies seven new types plus
ten original types and compares reopened values against the CSV.

Inspect the generated output in Family Editor. Apply types and review
doors, handles, toe geometry and carcass. Close without saving to retain
the verified output hash. Numerical verification alone does not certify
every geometric condition.

For placement keep a new local non-workshared project unsaved and activate
a graphical floor plan. Choose the generated RFA from its original outputs
run directory with its successful manifest. Confirm visual review and the
disposable destination. The command uses UIDocument.ActiveGraphicalView,
loads all expected symbols and places three new types at 2500 mm intervals
along X on the plan level. The tested type names correspond to MAN-02,
MAN-06 and MAN-07. A subsequent load is rejected.

## Outputs and interpretation

Each action creates an ignored outputs/p07_*/ directory with manifest.json
and generated_types.csv. Generation adds P07_Cabinet.rfa. Keep a generated
RFA together with its manifest. Placement checks the source run, file hash,
unchanged input hashes, names and dimensional results.

The manifest records status, stage, warnings, input integrity, identifiers,
transaction outcome and available instance IDs. The CSV contains requested
and reopened dimensions. Trial readings are in the JSON in_transaction_mm
fields. Blank CSV actual values are expected before reopening an output.

FAILED is expected for deliberately invalid input and conflicts. Read error,
stage and transaction together. A reporting failure can occur after commit.
If that happens during placement, inspect the project and discard the
disposable destination before attempting a new placement.

## Seed and model protection

Original reference, pristine seed and saved manual flexing fixture remain
immutable versioned inputs. The input manifest validates RFA/config bytes
on every action. Trials open an independent copy and close without saving.
Critical transaction failures roll back. Warnings also veto a transaction.

Do not modify frozen inputs to bypass validation. A new seed or whitelist
revision requires a deliberate configuration and fixture-contract update.
All placed instances are test content. Production workflows require their
own qualification and ownership decisions.
