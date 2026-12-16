# Fixture inventory

Authoritative file sizes and SHA-256 values are in fixtures/manifest.json. Paths are relative to Project 07. The SHA-256 manifest covers selected payload files and documentation. It excludes itself to avoid a circular dependency. Removed documentation is recorded in the cleanup ledger and historical manifest. Text is recorded with LF line endings to match Git attributes.

## Revit inputs

| Path | Purpose | Write policy |
|---|---|---|
| sample-models/01-original-families/Base Cabinet-Double Door.rfa | Original reference copied from Project 05 | Immutable |
| sample-models/02-seed/cabinet-seed.rfa | Pristine seed for future generation | Immutable; SaveAs to separate output |
| sample-models/03-flexing/cabinet-flexing-test.rfa | User-saved manual flexing evidence | Disposable; preserve this snapshot for reproducibility |

Original/seed: 487424 bytes each; SHA-256 A0EE6FDCF502439E1FE803654337C7C8681C5EB0A0097626C9FAFE61D6F322B5.

Saved flexing fixture: 819200 bytes; SHA-256 0D2DCFCF648DF9A76A650188C28807EB557B5F775567E21E6CE29414D62A41CE.

The flexing file has not been reopened or inspected programmatically here; types saved inside it must be checked locally before using it as evidence for additional tuples.

## Structured fixtures and evidence

config/ stores runtime assumptions and UI parameter facts, examples/ stores catalogs, tests/ stores manual observations and expected outcomes, and screenshots/ stores exact copies of user-provided Revit evidence.

No RVT load/placement fixture is provided yet. Create a disposable project locally during the future load/placement milestone.

## Exclusions

Numbered Revit backups, outputs, temporary files, journals, caches, private AGENTS instructions and private context are excluded. Binaries are ordinary Git blobs with text conversion disabled; no Git LFS dependency is introduced.
