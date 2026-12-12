# M00 repository readiness

M00 technical preparation is finalized for staged review. No commit or push is authorized yet. All actual Revit integration results are **NOT_RUN**. See [Cloud handoff](CODEX_CLOUD_HANDOFF.md) for the next implementation boundary.

## Available technical resources

The complete next-commit tree includes README, PLAN.md, both shared definitions, standards JSON and its documented contract, eleven selected fixtures, six-case expected matrix, inventory and hash manifest, manual checklist, local integration procedure, validation log and four preparation screenshots. Previously tracked unchanged resources remain in the tree even when they do not appear in the staged diff. Private local instructions and the full context plan are not dependencies.

The two shared GUIDs are documented throughout the configuration/environment:

- Canonical: f19af914-3a22-451e-b58d-4f82c4903b87.
- Conflict: 2a34579b-a651-42e1-ba25-6deb7bf530f6.

Definitions retain their original UTF-16 LE BOM, tab delimiters, headers/properties and bytes. Only their GUIDs differ. The five original hashes still match the initial baseline. The current eleven-file manifest was rechecked; no existing RFA bytes were modified.

## File size and GitHub limits

Selected fixture bytes: **7311526** (uncompressed sum of eleven paths, including identical original/controlled window bytes). Largest selected file: **1077248 bytes**. The final staged resource total is reported separately after index review and includes technical documents and screenshots. Git may deduplicate identical blobs and compress objects, so file-size sums are not push-pack sizes.

GitHub documents a 50 MiB warning threshold and 100 MiB regular-Git per-file limit, with a 2 GB enforced push-size limit. All selected files are below those per-file limits, and this small package does not approach the push limit. No LFS migration is required to satisfy those file limits for this package. This is not a prediction of future portfolio growth.

Sources reviewed: [GitHub large-file limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) and [repository limits](https://docs.github.com/en/repositories/creating-and-managing-repositories/repository-limits).

## Tracking and remaining boundaries

Root unrelated ignore rules are preserved. Project exact-path exceptions allow all eleven fixtures; the six numbered backups and unrelated temp/cache/journal/output files remain excluded. PLAN.md is technical and trackable. Private instructions, roadmap and personal context are excluded. Root private-instruction changes that were already present were preserved and included with the relevant ignore changes; no unrelated project resources are part of this staged review.

Project `.gitattributes` disables text/EOL conversion for `sample-models/**/*.rfa`, including the intentionally invalid text fixture. Its original CRLF bytes and 166-byte size must survive staging and Cloud checkout. Review compares every staged fixture blob with the raw working-file blob using `git hash-object --no-filters`; ordinary filtered hashes alone cannot verify this property.

Current branch: feature/05-family-library-auditor. No auditor implementation exists. Commit approval, repository privacy and applicable content-use confirmation before pushing Autodesk-derived content remain pending. No privacy setting was changed. Once an approved commit is pushed, Cloud can consume the complete tree; staging alone does not transfer files to Cloud.

Independent local metadata/compatibility checks, exact type inventory, Timber GUID evidence and eventual Revit integration acceptance remain pending. They do not prevent Cloud from implementing the pure M01 logic, but they prevent claims of Revit-tested behavior. The next milestone remains M01 only when requested.
