# Architecture

## Runtime flow

The pushbutton script obtains the active Revit application, displays actions
and delegates to p07_files.execute. Each action has a unique run directory.
execute records environment and hashes, invokes the action, checks inputs
again and writes generated_types.csv and manifest.json.

| Module | Responsibility |
|---|---|
| p07_files | Relative paths, file hashing, isolated copies and reporting |
| p07_seed | Category, inventory, parameter identity and baseline inspection |
| p07_catalog | Exact CSV header, names, numeric syntax and tuple whitelist |
| p07_generate | Protected-value snapshots, type creation and dimensional verification |
| p07_transaction | Explicit transaction lifecycle and failure handling |
| p07_output | Separate SaveAs, closing and independent reopened verification |
| p07_place | Verified source, destination guards, loading and placement |
| p07_ui | File selection, confirmation and graphical-view context |

## Seed and identity

FamilyManager exposes Parameters and Types. Candidates are selected uniquely
by English Definition.Name, then verified through BuiltInParameter,
ParameterUtils, ForgeTypeId, numeric ID, GetParameter and the label.
The guard requires editable, formula-free, non-reporting type Length
parameters with double storage.

The local seed reported Width as DOOR_WIDTH (-1001301), Height as
GENERIC_HEIGHT (-1001300) and Depth as GENERIC_DEPTH (-1010003).
Enum names alone do not select a parameter. Runtime round trips validate
the identity. Exact ForgeTypeId strings are preserved in the seed report.

## Generation

The parser validates the full catalog before generation. Names must not
conflict with existing types. generate snapshots the original values and
materials. Within one Transaction it selects the original 36-inch
CurrentType before each FamilyManager.NewType, converts requested
millimeters with UnitUtils and calls Set on the three resolved parameters.
Document.Regenerate precedes dimensional readback.

The batch is checked before and after commit. Original types, toe values
and material IDs are compared to their snapshots. RollbackProbe raises
after the first readback for the controlled rollback test. The handler
verifies the restored original inventory.

IFailuresPreprocessor records failure messages and requests rollback on any
message. Real regeneration or transaction failures propagate to execute.
The application never continues a failed generation as a successful batch.

## Persistence and reporting

p07_output.save uses SaveAsOptions with overwrite disabled in a unique
run directory. The working document closes without an additional save.
OpenDocumentFile reopens the new RFA for inventory/value verification.
Only reopened measurements populate the CSV actual-value fields.

Material and instance ElementId.Value values are normalized to Python int
before JSON serialization. Report writing follows the operation.
If final JSON writing fails, the operation may already have committed.
This remains an operational limitation and is documented for recovery.

## Placement

The UI captures UIDocument.Document and ActiveGraphicalView together.
Destination checks use that view and its GenLevel. An unsaved local
non-workshared writable project with a graphical floor plan is required.
Diagnostic fields identify the failing condition.

The source must be the full generated sample in its original outputs run
directory, with VALUES_VERIFIED, matching hashes and requested values.
Inside a destination transaction, LoadFamily uses rejecting
IFamilyLoadOptions and an out Family. Loaded symbols are checked against
the expected inventory and dimensions. Three symbols are activated and
placed with NewFamilyInstance. Bounding boxes must have spatial extent.
A bounding box check does not establish complete geometric correctness.

## Extension policy

Keep pure parsing separate from Revit-dependent modules. Preserve explicit
unit conversion, whole-file preflight, no-overwrite behavior and rollback.
Changes to seed revision, whitelist, hosting support or output/report
contract require focused tests and local Revit qualification. Do not infer
general support from one successful family.
