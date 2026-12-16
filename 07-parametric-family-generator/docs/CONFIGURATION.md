# Configuration and fixture maintenance

## Files

| File | Meaning |
|---|---|
| config/project.json | Seed location, units, tolerance and preparation metadata |
| config/seed_mapping.json | Baseline, protected fields, ten original names and parameter rules |
| config/validated_configurations.json | Seven approved complete dimensional tuples |
| fixtures/manifest.json | Trusted input hashes and current documentation metadata |

The source computes ROOT relative to the extension's lib directory.
SEED and OUTPUTS are defined in p07_files.py. Seed path and catalog units
must match the supported values. Several project.json fields describe the
M00 preparation snapshot and are not feature switches. In particular,
automation_integration_status and cloud_readiness do not report current
runtime validation. Use VERIFICATION.md and tests/local_results.csv.

verification_tolerance_mm is used for dimensional comparisons. It is 0.1 mm.
The seven tuples are a whitelist, not a dimensional envelope. The expected
catalog contains seven new names. The loader requires that full sample
for its three representative instances.

The runtime maps Width, Height and Depth to type Length parameters.
stable_api_identifier is null in M00 configuration. The implementation
discovers and validates the actual built-in identity at runtime.
The mapping's original category_api_verified flag remains historical.
Actual runtime identities are in the preserved seed report.

## Preserved values and inventory

All ten original type names are required. The baseline type is 36 inches.
Width, Height and Depth are the only setter targets. Toe Depth, Toe Height,
Cabinet Material, Door/Drawer Material and Handle Material are preserved.
Runtime checks compare their values for originals and newly created types.

## Hash scope

Every action validates the three selected RFA files and the three config
files from the manifest. Documentation entries are checked by the standalone
fixture test, not by the runtime input guard. The original 37-entry M00
manifest is archived at ../evidence/history/M00_manifest.json.

Approved cleanup removes superseded documentation entries. The closure refresh updates only remaining documentation hashes and
byte sizes in the active manifest. RFA/config entries remain byte-identical.
Historical run input hashes remain valid. Do not update hashes merely to
silence a mismatch in a model or configuration.

## Deliberate changes

For a new seed or tuple revision, preserve the old inputs, inspect category,
parameters and hosting, qualify dimensional cases in Revit, then update
mapping/whitelist and trusted hashes as one reviewed change. Revise the
expected counts and focused tests consistently. LoadFamily/placement
support for hosted content needs a separate architecture decision.

Developer extension work should preserve IronPython compatibility.
CPython-only libraries may be used for external checks but must not be
introduced into the button runtime without a verified design change.
