# Batch Family Parameter Manager

A pyRevit command that adds or updates the shared Text Type parameter
Portfolio_ContentCode across local RFA files. It previews changes, asks for
confirmation, saves independent copies and reopens them to verify the result.

Tested locally with Revit 2024.3 English, pyRevit 7.1 and IronPython 2.7.12.
The final positive run produced five verified family copies with 29 approved
type values. Standalone checks: 18 passed and one Windows symlink test skipped.
See [acceptance and limits](docs/ACCEPTANCE_SUMMARY.md) and
[validation evidence](docs/VALIDATION.md). No production-readiness or measured
time-savings claim is made.

## Install

1. Keep the complete 06-family-parameter-manager folder together on Windows.
   Use Revit 2024 with pyRevit attached; the observed update was 2024.3.
2. In pyRevit Settings, add this project's absolute src directory to the custom
   extension search paths. Load only one copy of FamilyParameterTools.extension.
3. Reload pyRevit, open a practice project and locate
   VDC / Content Tools / Batch Family Parameter Manager.

Runtime dependencies are Revit, pyRevit and Python/.NET standard facilities.
No external CPython packages are required. Standalone tests use CPython 3.12;
they do not execute Revit.

## First preview

The supplied config/type_values.csv has six approved Window codes. Create a
fresh working input from the preserved original while keeping it independent:

~~~powershell
New-Item -ItemType Directory -Path sample-models/02-working-families -Force
$workingFamily = 'sample-models/02-working-families/Window-Fixed.rfa'
if (Test-Path -LiteralPath $workingFamily) {
    throw 'Working file already exists; preserve it and choose a fresh scenario.'
}
Copy-Item -LiteralPath 'sample-models/01-original-families/Window-Fixed.rfa' -Destination $workingFamily
~~~

In config/change_rules.json keep:
- inputs.family_root: sample-models/02-working-families
- inputs.values_csv: config/type_values.csv
- execution.dry_run: true
- modification_policy.overwrite_existing: false

Keep working RFAs closed in Revit. Click the button and inspect the JSON output.
The original Window should produce one ADD and six SET actions. Dry run reads
families without Transactions, saves or execution reports. READY means a
candidate plan, not a completed modification.

## Execute a reviewed plan

Set execution.dry_run=false, click again and review the newly generated plan.
Check family/type identities, requested values and overwrite policy before
choosing Execute this plan. Cancel declines the plan. The write path accepts
only the configured working-family root or a project-relative outputs/ input
root; it never enables execution directly against preserved fixture folders.

A successful family has terminal status COMMITTED_SAVED_VERIFIED:
Transaction committed, independent SaveAs succeeded, and reopened metadata and
all expected values matched. One conflict blocks the whole affected family.
Other families continue after recoverable failures. Uncertain ownership,
rollback or closure stops the remaining batch.

After the run, restore dry_run=true and overwrite_existing=false. These settings
are edited in the JSON; the tool does not automatically reset them.
Use only verified copies for downstream work.

## Inputs and reports

JSON defines the canonical shared parameter and policy. CSV supplies explicit
values per actual family type:

~~~csv
relative_path,type_name,new_value
Window-Fixed.rfa,"24"" x 36""",WIN-FIX-2436
~~~

A missing parameter requires a value for every existing type. The example row
above illustrates syntax; it is not sufficient coverage for the six-type Window.
The included main CSV is complete for that fixture.

Default behavior fills missing/empty values and preserves differing existing text.
Overwrite requires explicit overwrite_existing=true plus plan confirmation.
The tool never automatically deletes, renames, replaces or converts parameters.
See [input contract](docs/INPUT_CONTRACT.md).

Each non-dry execution review creates outputs/<run-id>/:
- change_plan.csv: requested operations and source revisions.
- changes.csv: terminal status, Transaction/save/verification stages and hashes.
- copies/: only independently saved outputs; absent if no copies were saved.

Report CSV is UTF-8 without BOM, comma-delimited, with standard quoting and CRLF.
Import codes/identifiers as text. Declined execution writes cancellation reports
but no RFA. Unverified files can remain after a failed SaveAs/reopen attempt;
exclude them from later inputs.

## Maintenance and reproduction

- [Documentation map](docs/README.md)
- [Architecture and Revit API boundaries](docs/ARCHITECTURE.md)
- [Operations, reports, recovery and troubleshooting](docs/OPERATIONS.md)
- [Validation, evidence and test commands](docs/VALIDATION.md)
- [Final acceptance scope and limitations](docs/ACCEPTANCE_SUMMARY.md)

Standalone checks, from the project directory:

~~~powershell
$env:PYTHONPATH = 'src/FamilyParameterTools.extension/lib'
python -B -m unittest discover -s tests -v
~~~

tests/fixture_manifest.csv records 13 immutable resources: 11 selected RFA and
two Shared Parameter definitions. Working copies, backups and outputs stay
ignored. Raw fixture bytes are protected by .gitattributes.
tests/inputs/m06-five-positive.csv reproduces the approved 29-value final batch,
using fresh copies of the five original families. The controlled negative
families intentionally contain GUID/scope conflicts and must not be substituted
for those positive inputs.

Project 05 integration consumes versioned exports through p06.audit; it does
not import or modify Project 05 code. Only the Window output has an independent
real after-audit in the recorded evidence.
