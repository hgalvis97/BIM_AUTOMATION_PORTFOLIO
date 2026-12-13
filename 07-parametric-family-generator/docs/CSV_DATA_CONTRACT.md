# Dimensional catalog contract v1

## Format

UTF-8 without BOM, comma-delimited, LF line endings, decimal point, no thousands separators. Standard CSV double-quote escaping. One header with this exact order:

type_name,width_mm,height_mm,depth_mm

Dimensions are explicitly in millimeters. UI source values in inches are multiplied by 25.4 exactly. Type names use the CAB_P07_ prefix and must be unique and absent from the seed. Names are labels; dimensions must be read from columns.

## Validation

All dimensions must be nonempty, numeric, finite and greater than zero. Reject NaN and infinity. Configuration acceptance uses complete validated tuples, not independent dimension ranges. Do not introduce arbitrary supported ranges. Proposed verification tolerance: 0.1 mm; this is a project acceptance tolerance, not a measured Revit accuracy claim.

Reject empty/duplicate/existing type names and names disallowed by Revit. Preflight all rows before any model mutation.

- catalog_valid.csv: seven user-confirmed valid tuples; intended to create seven new types.
- catalog_invalid.csv: three deliberately malformed rows; expected preflight rejection.
- catalog_mixed.csv: valid and invalid rows combined; expected whole-file rejection and zero new types.

Per-row ACCEPT/REJECT describes validation, not partial generation. A valid row inside a rejected mixed file must not be created.

## Invalid cases

1. Negative width (-25.4 mm): NON_POSITIVE_DIMENSION.
2. Zero height: NON_POSITIVE_DIMENSION.
3. Nonnumeric depth (not_a_number): INVALID_NUMBER.

These are input validation fixtures, not claims about failed Revit geometry. Do not test them by modifying the seed in Revit.

## Change control

The final seven exact tuples are frozen by user confirmation with M00 scope reduced from ten to seven. Schema changes require a version and migration note. Keep requested vs actual values separate in future output. Future report fields should include run ID, type name, requested and actual dimensions, status and error. Do not implement that report during M00.
