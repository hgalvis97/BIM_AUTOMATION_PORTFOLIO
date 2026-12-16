# Catalog and report contracts

## Catalog v1

Use UTF-8 without BOM, comma delimiters, LF line endings and decimal points.
The exact header and order are

```csv
type_name,width_mm,height_mm,depth_mm
```

All dimensions are millimeters. Empty, zero, negative, nonnumeric, NaN,
infinite and exponent-form values are rejected by strict decimal parsing.
Decimal tuple normalization removes insignificant trailing zeros.
Names begin CAB_P07_, have nonempty suffixes and valid Revit characters,
and are unique case-insensitively across incoming and existing types.

Only the complete tuples in config/validated_configurations.json are
accepted. Axis values are not independently combinable. 1 inch = 25.4 mm.
The verification tolerance is 0.1 mm. The approved valid sample is

| Type name | Width mm | Height mm | Depth mm |
|---|---:|---:|---:|
| CAB_P07_W36_H34p5_D24 | 914.4 | 876.3 | 609.6 |
| CAB_P07_W24_H34p5_D24 | 609.6 | 876.3 | 609.6 |
| CAB_P07_W30_H34p5_D24 | 762 | 876.3 | 609.6 |
| CAB_P07_W36_H30_D24 | 914.4 | 762 | 609.6 |
| CAB_P07_W36_H34p5_D18 | 914.4 | 876.3 | 457.2 |
| CAB_P07_W30_H30_D18 | 762 | 762 | 457.2 |
| CAB_P07_W48_H30_D24 | 1219.2 | 762 | 609.6 |

catalog_invalid.csv deliberately uses width=-25.4, height=0 and
depth=not_a_number in three separate rows. Expect NON_POSITIVE_DIMENSION
twice and INVALID_NUMBER once. catalog_mixed.csv combines seven valid and
three invalid rows. Whole-file preflight rejects the entire mixed batch.
A row-level ACCEPT does not authorize partial creation.

The scope was reduced from ten to seven valid tuples by user approval.
No schema version or seven-case scope change is made in this delivery.

## Run manifest

manifest.json is written per action in outputs/p07_*/ and contains run_id,
action, status, stage, warnings, version/build, inputs and inputs_unchanged.
Available fields depend on the action and how far execution progressed.

Seed inspection adds identifiers, baseline_mm and existing_types.
Generation records original snapshots, rows, transaction and trial readback.
Successful SaveAs/reopen adds verified and output_sha256.
Placement adds source_run, source_sha256, destination, level and placements.
Errors use error and possibly integrity_error. JSON ID fields use Python
integer values to preserve Revit 64-bit IDs without truncation.

Do not require optional success fields in failed reports. Final report
writing can fail independently of a model transaction. An empty JSON is
incomplete evidence, even if a CSV exists.

## CSV report

generated_types.csv uses this order

```csv
run_id,type_name,line,validation,requested_width_mm,actual_width_mm,requested_height_mm,actual_height_mm,requested_depth_mm,actual_depth_mm,status,error
```

It is UTF-8 CSV with LF records and escaped cells. Actual values are filled
only after successful reopened verification. Trial measurements remain
in JSON. Actions without rows produce only the header. The report guards
spreadsheet formula prefixes and preserves raw values in JSON.

## Change management

A schema change requires a version and migration note. A new whitelist
requires local qualification and aligned expected results.
Keep requested values, measured values, row validation and batch status
separate. Preserve historical reports without rewriting their outcomes.
