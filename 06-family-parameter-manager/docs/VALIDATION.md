# Validation and Reproduction

Scope: focused M01-M06 technical acceptance on Revit 2024.3 English,
pyRevit 7.1 banner 7.1.0.26319+1907:2712:2024.3.30 and IronPython 2.7.12.
The separate About build and a clean-machine installation were not certified.
See ACCEPTANCE_SUMMARY.md for final results and known limitations.

## Standalone tests

From the project directory with CPython 3.12:

~~~powershell
$env:PYTHONPATH = 'src/FamilyParameterTools.extension/lib'
python -B -m unittest discover -s tests -v
~~~

Observed local result: 19 discovered, 18 passed, one Windows symlink test skipped,
zero failures. See evidence/m06/standalone-suite.txt.
Tests use temporary synthetic data and controlled adapters; they are not Revit
integration runs. The corrected loader test isolates its input CSV and no longer
assumes the real approved CSV is empty.

| Tests | Coverage |
|---|---|
| test_plan.py | Definition conflicts, policy, missing type coverage, CSV/config validation |
| test_writer.py | Start/commit/rollback states and global definition selection restoration |
| test_execution.py | Source invalidation, assignments, save collisions/exceptions, reopened values/metadata |
| test_batch.py | Mixed outcomes, cancellation, repeat runs, dry run and safety stop |
| test_audit.py | Export identities, revisions, incompatible standard and unresolved conflict behavior |
| test_acceptance.py | Resource hashes/sizes, matrix, invalid inputs, safety stop, five positives plus conflict |

Runtime source syntax can be compiled without executing it in native Windows
PowerShell using the installed pyRevit assemblies:

~~~powershell
$engineDirectory = Join-Path $env:APPDATA 'pyRevit-Master/bin/netfx/engines/IPY2712PR'
foreach ($name in @('pyRevitLabs.Microsoft.Scripting.dll',
                    'pyRevitLabs.Microsoft.Dynamic.dll',
                    'pyRevitLabs.IronPython.dll')) {
    [Reflection.Assembly]::LoadFrom((Join-Path $engineDirectory $name)) | Out-Null
}
$engine = [IronPython.Hosting.Python]::CreateEngine()
Get-ChildItem src -Recurse -Filter '*.py' | ForEach-Object {
    $engine.CreateScriptSourceFromFile($_.FullName).Compile() | Out-Null
}
~~~

Observed result: eight production sources compiled with IronPython 2.7.12.0.
Use native Windows PowerShell for these .NET Framework assemblies; compilation
is not UI/API runtime verification. See evidence/m06/ironpython-syntax.txt.

## Immutable fixtures

tests/fixture_manifest.csv contains 13 resource records:
five originals, five controlled copies, one intentional text RFA and two
definition TXT files. Category/inspection fields describe preparation history;
the test matrix and current evidence record actual acceptance.
Do not update a baseline silently after saving a fixture.

~~~powershell
Import-Csv tests/fixture_manifest.csv | ForEach-Object {
    $actualHash = (Get-FileHash -LiteralPath $_.relative_path -Algorithm SHA256).Hash
    if ($actualHash -ne $_.copy_sha256) { throw $_.fixture_id }
    if ((Get-Item -LiteralPath $_.relative_path).Length -ne [long]$_.file_size_bytes) {
        throw $_.fixture_id
    }
}
~~~

Close user-open fixtures before hashing. All 13 final hashes and sizes matched.
The invalid-family.rfa is intentional plain text. Preserve .gitattributes so Git
does not alter its bytes. Controlled Elbow and Timber intentionally conflict;
positive acceptance uses copies of the originals instead.

## Actual local evidence index

| Check | Actual result | Reproduction/evidence |
|---|---|---|
| Empty input | Rejected before preview | tests/inputs/m01-empty.csv; screenshots/06-m01-01-empty-csv.png |
| Missing Window parameter | One ADD, six SET in preview | Main six-row CSV; screenshots/06-m01-02-window-preview.png |
| Incomplete coverage | CONFLICT and blocked assignments | tests/inputs/m01-incomplete-coverage.csv; screenshots/06-m01-03-incomplete-coverage.png |
| Equality/preservation/GUID/scope | Expected operations; no partial family changes | tests/inputs/m01-final-preview.csv; evidence/m01-final-observations.csv |
| Successful Window addition | Committed/SAVED/VERIFIED | evidence/m02-success-{plan,changes}.csv |
| Declined confirmation | No Transaction/save | evidence/m02-declined-changes.csv |
| Post-ADD rollback | Actual RolledBack, parameter absent, selection restored | evidence/m02-rollback-check.json; tests/M02_ROLLBACK.md |
| Distinct saved type codes | Two manual captures plus all-six automated reopen check | screenshots/06-m03-01-window-2436.png and 06-m03-02-window-3660.png |
| Explicit overwrite | One SET/OVERWRITE; other five types preserved | tests/inputs/m03-overwrite.csv; evidence/m03-overwrite-{plan,changes}.csv |
| Mixed batch | One verified copy, one no-change, two conflicts, one error | tests/inputs/m04-mixed.csv; evidence/m04-mixed-{plan,changes}.csv |
| Corrected-output repeat | Six NO_CHANGE; no Transaction/save/new RFA | tests/inputs/m04-repeat.csv; evidence/m04-repeat-{plan,changes}.csv |
| Cancellation/recovery policy | Five relevant controlled-adapter tests passed | evidence/m04-batch-tests.txt; live progress UI remains unexecuted |
| Actual re-audit integration | One comparable FIXED finding; Window 12 PASS checks | evidence/m05/README.md, comparison.csv and comparison-summary.json |
| Final positive batch | Five distinct verified outputs; 29 approved values | tests/inputs/m06-five-positive.csv; evidence/m06/five-positive-{plan,changes,lineage}.csv |

Reproduction CSV relative paths are relative to their selected scenario's input
root, not to the test CSV's own directory. Invalid-file and blocked-test labels
are synthetic rejection-case data, not approved write values for real families.
Keep those scenarios separate from positive output generation.

## Live run identifiers and lineage

- Addition: e1e144a6-c505-4766-8553-381a890d4f4f.
- Declined run: 07e01055-b5f5-421c-8b1a-cf3f409a3864.
- Rollback harness: 895142c4-f2ab-4e03-a9c5-3a9b392b8e21.
- Explicit overwrite: ba9535b1-5b43-4bf0-bfd6-8021f4a014f3.
- Mixed batch: fd0ceb04-fba5-45e0-b5b4-774af2a9a249.
- Repeat: ee58d376-cdde-44fa-96d1-bf225d01602e.
- P05 baseline: 2ddd2766-07c6-43e6-b49e-39ed5c636a73.
- P05 actual Window after audit: d0902983-086a-4925-8ea0-101b5a9b6cc1.
- Final positive batch: 92bd8a12-e398-41ca-83c5-574130b702ff.

Raw outputs are local under outputs/ and are not shipped as verified model
deliverables. Selected report/evidence files are retained in docs/evidence.
Screenshots can be clipped; the underlying report is authoritative for complete
counts. Hashes identify revisions; equal file names do not.

## Reproduce the important Revit checks

Use independent copies and record config/input revision, actual environment,
source/output hashes, expected/actual and evidence. Do not run a later procedure
against a fixture already modified by a prior test.

1. Preview complete and incomplete missing-parameter coverage; reject empty CSV.
   Check equality, default preservation and controlled definition conflicts.
2. Execute a missing-parameter case, inspect the report and independently view
   selected saved values. Reopen verification must cover the full expected map.
3. For actual rollback use the dormant harness instructions, not a production
   failure switch. It injects after ADD and closes without saving.
4. Test explicit overwrite on a fresh compatible copy. No output overwrite.
5. Run the mixed inputs, then repeat only on verified corrected outputs.
6. For five positives, copy all five original baselines and use the approved
   29-row final CSV. Require five READY plans before confirming. Expect exactly
   five verified outputs; controlled negative families are a separate scenario.
7. For external re-audit use matching standard/version and real verified outputs;
   compare through p06.audit as described in OPERATIONS.md.

Present-empty-value execution, progress-bar UI cancellation and exceptional API
failures do not all have independent live acceptance. Preserve the distinction
between local Revit evidence, adapter coverage, skipped tests and unexecuted cases
in tests/expected_results.csv. Do not infer benchmark savings or a recorded demo.

## Post-consolidation check

After the reviewed removal of nine historical documents/data indexes and four
redundant placeholders, the standalone suite again completed with 18 passed,
one Windows skip and zero failures (19 discovered, 0.339 seconds).
All 13 fixture checks still passed. Thirteen local Markdown links across
11 retained documents resolved; obsolete document references were removed.
Runtime package files, test harness, contracts and actual evidence remain intact.
No production Python source, fixture bytes or Git history was rewritten.
