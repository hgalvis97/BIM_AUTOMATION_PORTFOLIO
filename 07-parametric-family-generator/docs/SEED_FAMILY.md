# Cabinet seed and parameter inspection

## Provenance

Source: Project 05, sample-models/01-original-families/Base Cabinet-Double Door.rfa. This is the original residential cabinet, not the controlled metadata-deficient test family. The source was read and copied without changes.

Project 07 paths:

- sample-models/01-original-families/Base Cabinet-Double Door.rfa: preserved reference.
- sample-models/02-seed/cabinet-seed.rfa: pristine generation input.
- sample-models/03-flexing/cabinet-flexing-test.rfa: saved disposable manual work.

The original and seed have identical SHA-256 hashes; the saved flexing copy has a different hash, as expected. See fixtures/manifest.json.

## Observed family

Revit 2024.3 Family Editor; category Casework. Initial active type: 36". Existing types observed in the selector: 1000mm, 24", 27", 30", 33", 36", 39", 42", 45", 48". Names do not prove actual dimensional values for every type.

| UI parameter | Initial value (in) | Millimeters | UI identity | Scope | Data type |
|---|---:|---:|---|---|---|
| Width | 36 | 914.4 | Built-in parameter | Type | Length |
| Height | 34.5 | 876.3 | Built-in parameter | Type | Length |
| Depth | 24 | 609.6 | Built-in parameter | Type | Length |
| Toe Depth | 3 | 76.2 | Not inspected | Not inspected | Not inspected |
| Toe Height | 3.5 | 88.9 | Not inspected | Not inspected | Not inspected |

Width, Height and Depth are grouped under Dimensions and their Formula cells were empty in the observed dialog. This does not establish the absence of all geometric constraints or dependent formulas. Constraints and references exist in plan views; no exhaustive constraint audit was performed.

Material parameters observed: Cabinet Material, Door/Drawer Material and Handle Material. Material assignment, toe dimensions and family metadata are outside dimensional generation scope and must be preserved.

## Editability and evidence limits

A new TEST_W30_H34.5_D24 type was created and Width changed from 36 to 30 inches. Plan evidence shows Width = 2 feet 6 inches and Depth = 2 feet; subsequent 3D evidence shows no obvious deformation. The user confirmed the independent Height = 30 inch test and supplied a 3D view.

The user subsequently reported the proposed candidate configurations as validated. The seven exact accepted tuples are recorded in tests/manual_observations.csv and config/validated_configurations.json. No warning was shown in the supplied screenshots; a complete warning review was not recorded. The 42 inch proposal is excluded from the accepted catalog. A 3D screenshot alone does not prove all numerical values, hidden geometry, API setters or saved/reopened integrity.

Built-in enum identifiers and numeric parameter IDs have not been extracted from Revit. config/seed_mapping.json records UI-confirmed facts and leaves stable API identities unresolved for local preflight. Never claim API mapping verification from a UI label alone.

No min/max family limits have been established. Validated discrete cases do not imply a continuous safe range.
