# Static preparation validation

Date: 2026-12-13.
Scope: contracts, synthetic fixtures, documentation and Git packaging.
No auditor code was implemented.

Executed with PowerShell:
- ConvertFrom-Json: five JSON resources parsed.
- Test-Json -SchemaFile: standard and two inventories satisfy their structural schemas.
- Import-Csv: 37 unique expected row identities, all actual_status=NOT_RUN.
- Get-FileHash -Algorithm SHA256 and file Length: seven present manifest entries verified.
- git diff --check: no whitespace errors.
- git check-ignore: selected RVTs allowlisted; backup/journal/private instructions excluded.
- git check-attr: reference.rvt binary, with diff/merge/text unset.

Synthetic oracle counts (not actual comparator output):
reference: 19 PASS.
target: 11 PASS, 1 MISSING, 4 MISMATCH, 1 EXTRA, 1 NOT_EVALUATED.
Semantic runtime validation and all comparator tests: NOT_RUN.
Revit API/integration: NOT_RUN.
reference.rvt is preserved with SHA-256
e08024ed8724ffaa97eb1e501b3a620904f161b752f4f65a226be7df45485e34.
No commit or push is part of preparation.

## Saved-model preparation update - 2026-12-15

The earlier hash above describes the initial fixture, not the current reference.
The manifest now records both saved/closed models, real candidate configuration,
expected manual rows, shared definition and packaged reference screenshots.
No model bytes were changed by documentation/fixture packaging.
Manual oracle: reference 19 PASS; target 10 PASS, 2 MISSING, 3 MISMATCH, 1 EXTRA.
These are expected outcomes, not actual test results.
Current static checks include JSON Schema validation and manifest SHA-256/size consistency.
Pure comparator and Revit integration tests remain NOT_RUN.
