# Troubleshooting and maintenance

## Common failures

| Symptom | Meaning and response |
|---|---|
| M00 integrity failure | An RFA/config no longer matches its trusted hash. Compare against version control and investigate the change. Preserve the changed copy. |
| NON_POSITIVE_DIMENSION or INVALID_NUMBER | Fix the specified source line and dimension in a separate CSV. |
| UNAPPROVED_TUPLE | Use an approved complete tuple or qualify a new configuration explicitly. |
| NotFloorPlan | Check the diagnostic destination object. Activate a graphical Floor Plan associated with a level. |
| HasDocumentPath | Placement requires an unsaved disposable project under the current test workflow. |
| P07_Cabinet already loaded | Conflict protection stopped before writes. Retain existing instances and use a separate disposable project for a new placement trial. |
| Int64 is not JSON serializable | Convert Revit ElementId.Value to Python int at the recorded-data boundary. Known material and placement fields have been corrected. |
| Empty JSON after a traceback | The report failed. Do not infer transaction outcome from file existence. Check CSV, traceback and destination model. |
| Output changed or unverified | Placement rejected an RFA/report mismatch. Use the original reviewed output or regenerate. |

The browser-focus bug was reproduced locally. Document.ActiveView could
refer to ProjectBrowser despite an open plan. The UI now obtains
UIDocument.ActiveGraphicalView and passes that same view into destination
validation and level selection. A graphical Elevation or 3D view is still
rejected. Other open projects are allowed. Only the active destination is used.

## Source map

| Module | Responsibility |
|---|---|
| script.py | Action selection and final result dialog |
| p07_files.py | Relative paths, hashes, working-copy lifecycle and reports |
| p07_seed.py | Built-in identity verification, baseline and type inventory |
| p07_catalog.py | Strict CSV parsing and complete-tuple whitelist |
| p07_generate.py | Original-value snapshot, NewType, Set, Regenerate and readback |
| p07_transaction.py | Transaction start, failure veto, commit and rollback |
| p07_output.py | Separate SaveAs, close, reopen and verification |
| p07_place.py | Source/destination guards, loading, symbols and instances |
| p07_ui.py | File selection, confirmations and graphical-view context |

FamilyManager.CurrentType selects the 36-inch source before each NewType.
Only Width, Height and Depth receive setters. UnitUtils converts millimeters
to internal units. FamilyType.AsDouble and conversion back to millimeters
provide readback. The snapshot retains original dimensions, toe values
and material IDs. Preserve these responsibilities when changing the code.

## Relevant checks

From the project directory run
python -B -m unittest discover -s tests -v
with a compatible CPython installation for the mocked suite.
tests/ironpython_check.py checks runtime syntax, files and catalogs in
IronPython without running Revit. tests/check_api.py reads the supplied
RevitAPI.xml and checks selected signatures without loading Autodesk DLLs.

RevitAPIUI.ActiveGraphicalView was verified against Autodesk's 2024
documentation and exercised by the successful local placement after the
browser-focus correction. The 55-signature XML script covers RevitAPI.dll
members and is not an exhaustive API compatibility test.

The standalone suite uses mocked Revit objects. Re-run the affected local
Revit cases when changing API calls, transactions, file lifecycle, units,
parameter identity resolution or serialization.
