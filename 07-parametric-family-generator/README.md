# Parametric Family Generator

A pyRevit tool that creates seven residential cabinet family types from CSV
using an existing parametric Autodesk cabinet seed. It preserves the seed's
geometry, materials, toe dimensions and ten original types.

## Delivery status

The end-to-end workflow has been executed locally in Revit 2024.3.
Seven generated types were saved, reopened and dimensionally verified.
Three representative instances were loaded and placed in a disposable RVT.
A repeated load was rejected before writes.

Delivery review is ready for approval with documented limitations.
Full original acceptance coverage is incomplete. See
[acceptance review](docs/FINAL_ACCEPTANCE.md) and
[actual validation record](VERIFICATION.md). Instance dimensions were confirmed
by the user. Dimensioned project screenshots have not been supplied.

## Requirements and installation

Use Windows, Autodesk Revit 2024.3 with English UI, pyRevit 7.1 and its
IronPython engine. The tested Revit build is 24.3.30.11.
Runtime code uses the Python standard library, pyRevit and the installed
Revit API. No additional CPython runtime dependencies are required.

Keep the complete project directory together. Add its src directory to
pyRevit's custom extension search paths and reload pyRevit.
Open a disposable document. Find
**VDC > Content Tools > Parametric Family Generator**.

## Workflow

1. Run **Inspect seed** and expect SEED_CHECKED.
2. Run **Preview CSV** with examples/catalog_valid.csv and expect seven rows.
3. Optionally exercise **Trial on copy** with rollback or complete-batch mode.
4. Run **Generate RFA**, choose the valid catalog and approve the preview.
   Expect VALUES_VERIFIED and a unique outputs/p07_*/P07_Cabinet.rfa.
5. Review the generated geometry in Family Editor and close without saving.
6. In a new unsaved local RVT with a graphical Floor Plan active, run
   **Load and place sample** and choose the verified output.
   Expect PLACED and three cabinets at 2500 mm insertion intervals.

The placement destination must be unsaved, writable and non-workshared.
Other open documents are allowed. Floor-plan selection uses
UIDocument.ActiveGraphicalView to avoid Project Browser focus errors.

## Documentation

| Topic | Document |
|---|---|
| Installation and operation | [User guide](docs/USER_GUIDE.md) |
| Source responsibilities and API flow | [Architecture](docs/ARCHITECTURE.md) |
| Configuration and extension boundaries | [Configuration](docs/CONFIGURATION.md) |
| CSV and report contracts | [Data contract](docs/CSV_DATA_CONTRACT.md) |
| Reproduction and test procedures | [Testing](docs/TESTING.md) |
| Actual results and known limitations | [Verification](VERIFICATION.md) |
| Troubleshooting and maintenance | [Maintenance](docs/MAINTENANCE.md) |
| Independent technical handoff | [Handoff](docs/TECHNICAL_HANDOFF.md) |
| Approved cleanup and directory tree | [Cleanup proposal](docs/CLEANUP_PROPOSAL.md) |
| Representative reports and images | [Evidence index](evidence/README.md) |

## Safety and boundaries

Inputs are immutable. Creation uses a verified temporary seed copy.
Generation modifies only three lengths on new types inside a transaction,
regenerates and verifies values. Critical failures roll back.
Transaction warnings veto the operation.

Only seven discrete approved dimensional tuples and this seed revision are
qualified. Placement supports unhosted OneLevelBased Casework. Arbitrary
families, continuous dimension ranges and other Revit versions are unverified.

Each action writes reports to an ignored outputs directory. Keep a generated
RFA with its successful run manifest. Do not save manual changes into the
verified output before placement. A reporting failure can occur after a
transaction commits. Inspect and discard the disposable destination if needed.

## Validation summary

Previously executed checks include 29 passing standalone tests, 55 required
signatures found in the installed RevitAPI.xml and a hosted IronPython
runtime smoke check. Recorded Revit runs cover the primary workflow.
No tests were rerun during the DOCUMENT-mode closure review.

M00-M06 commits are retained individually. Approved cleanup is applied.
Use Git history and remote refs to identify the published closure revision.
Integration into main is a separate action.

The previously reviewed local generated RFA was later modified. Its original
manifest must not be reused to claim verification of those changed bytes.
Regenerate a fresh output before further placement. Preserved evidence
describes the original successful run. See VERIFICATION.md.
