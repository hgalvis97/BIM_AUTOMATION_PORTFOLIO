# M00 preparation and independent Revit verification

Technical file preparation is complete; saved-family metadata and auditor acceptance are not independently verified. The user prepared controlled conditions manually. All future auditor actual results remain NOT_RUN.

| ID | Check | Acceptance | Current evidence/status |
|---|---|---|---|
| ENV-01 | Revit release and pyRevit engine | Exact build, English UI, attachment and engine recorded | English UI observed; release/engine pending |
| ENV-02 | Inspect ten valid saved files | Actual categories, compatibility, type names/counts recorded | PENDING_LOCAL_VERIFICATION |
| BIM-01 | Load both shared definition files | Correct name, Text, properties and respective GUIDs recognized | Static identity/encoding checks passed; Revit loading pending |
| BIM-02 | Door compliant condition | Canonical shared GUID, Text, Type, Identity Data, nonblank on every type | Screenshot shows one type/value; complete saved-file verification pending |
| BIM-03 | Window missing condition | Portfolio_ContentCode absent throughout the saved family | Screenshot supports visible absence; API verification pending |
| BIM-04 | Cabinet empty condition | Canonical shared Text Type parameter; at least one affected type blank | Screenshot shows visible empty value; API verification pending |
| BIM-05 | Elbow wrong scope | Canonical shared Text parameter is Instance instead of Type | Screenshot shows Instance selected; saved state/GUID pending |
| BIM-06 | Timber wrong GUID | Same name, conflicting GUID, otherwise correct setup | User-prepared; GUID screenshot/API evidence pending |
| SAFE-01 | Original preservation | Five SHA-256 values match initial baseline | PASS: file hashes checked |
| SAFE-02 | Current snapshot | Eleven selected files have actual sizes and hashes | PASS: user closed documents; all eleven hashed |
| EDGE-01 | Invalid fixture | Separate explicit text file with .rfa extension | Created; actual FILE_OPEN_ERROR execution NOT_RUN |
| GIT-01 | Fixture tracking | Eleven exact paths eligible; six backups excluded | PASS: tracking authorized and verified; commit/push not authorized |
| GIT-02 | Publication authorization | Final staged commit approval; privacy and content-use confirmation before pushing Autodesk content | PENDING |

Use [tests/expected_results.csv](expected_results.csv) for the six canonical outcomes and [fixture_manifest.csv](fixture_manifest.csv) for the exact files. Record date, commit SHA, environment, file hash, steps, expected/actual result and evidence for each independent Revit check. Refresh hashes after any fixture save.

The historical baseline under examples remains unchanged; prior lock statuses describe that earlier snapshot. Keep the elbow's single Standard type. Do not assume proposed door dimensions represent the complete saved list. Do not modify originals, force-close user documents, replace GUID definitions or confuse manually prepared conditions with executed auditor results.

Once M00 verification is recorded, begin M01 discovery/configuration validation. Later integration tests must check document closure, unchanged original hashes, already-open file handling, invalid-file isolation and report reconciliation.


Follow [REVIT_INTEGRATION.md](REVIT_INTEGRATION.md) after implementation. All actual integration results remain NOT_RUN; staging real binaries does not establish metadata validity.
