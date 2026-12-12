# BIM standards — initial definition

## Shared parameter identity

| Property | Required value |
|---|---|
| Name | `Portfolio_ContentCode` |
| GUID | `f19af914-3a22-451e-b58d-4f82c4903b87` |
| Definition file group | `Portfolio_Standards` (ID `1`) |
| Data type | Text (`TEXT` in the definition file) |
| Family binding | Type |
| Family UI parameter group | Identity Data |
| Value | Nonblank after trimming whitespace, for every family type |

The existing shared parameter file is the identity source; do not regenerate its GUID. Its group organizes definitions in the text file and does not specify the parameter group displayed in Family Types. Type binding and values are assigned when adding the parameter to a family; the shared parameter text file alone does not set them.

Initial scope is the five selected local families. Actual category keys must be recorded as language-independent Revit identifiers after inspection. Do not infer `OST_*` keys from filenames or translated labels. `config/family_standards.json` is a draft declaration with no active category rules; the future validator must reject an empty rule set before an audit can claim conformance.

No company classification, uniqueness constraint, code syntax or external standard compliance is asserted. Synthetic values such as `P05-DOOR-001` are suitable for controlled fixtures only.

## Controlled fixture preparation (pending)

Preserve the originals and existing working copies. Use the agreed assignments in [expected_results.csv](../examples/expected_results.csv) when preparing the five working families. Do not overwrite work in progress. Create additional separately named variants only for supplementary cases:

| Variant | Intended setup | Expected future result |
|---|---|---|
| Compliant | Correct shared GUID, Text, Type; nonblank on all types | PASS |
| Missing | Required parameter absent | FAIL: missing parameter |
| Blank | Correct definition; at least one type has no text or whitespace only | FAIL for that type |
| Wrong GUID | Same name but a different shared GUID | FAIL: identity mismatch |
| Wrong binding | Correct shared definition added as Instance | FAIL: binding mismatch |
| Invalid file | A separate text fixture with `.rfa` extension, never an overwritten RFA | Explicit file error |

These are expected results, not executed tests. Do not classify the current working copies as completed variants. Use a family with at least two types for per-type value checks; retain the PVC elbow's single Standard type. Record real type names before use.

## Manual setup in Revit (pending)

1. Open a disposable working family copy in the compatible Revit release.
2. Select this project's `config/shared_parameters.txt` using Manage > Shared Parameters. Record the previous file selection so it can be restored.
3. In Family Types, add the existing shared definition from `Portfolio_Standards`; select Type and confirm Text. Set the family UI parameter group to Identity Data separately.
4. For a compliant variant, assign a synthetic content code to every type. Save only the separately named fixture.
5. Inspect the definition/GUID independently, record category and type names, close the fixture and capture its hash and expected findings.

Keep source files unchanged. The eventual auditor must open and close only its own documents without saving and must not change families to satisfy a rule.

## Autodesk references (Revit 2024)

- [Definition file and GUID layout](https://help.autodesk.com/cloudhelp/2024/ENU/Revit-API/files/Revit_API_Developers_Guide/Basic_Interaction_with_Revit_Elements/Parameters/Shared_Parameters/Revit_API_Revit_API_Developers_Guide_Basic_Interaction_with_Revit_Elements_Parameters_Shared_Parameters_Definition_File_html.html)
- [Add shared parameters to families](https://help.autodesk.com/cloudhelp/2024/ENU/Revit-Model/files/GUID-B70B059A-66B1-4E35-A143-F9C1DB8FBA55.htm)
