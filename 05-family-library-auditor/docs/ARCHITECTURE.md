# Architecture and maintenance

The [command](../src/FamilyAuditTools.extension/VDC.tab/Content%20Tools.panel/Revit%20Family%20Library%20Auditor.pushbutton/script.py) owns the pyRevit dialogs, progress bar and HTML output. Its project root is five directories above the pushbutton folder. Keep the extension under `src/`. The [library](../src/FamilyAuditTools.extension/lib/p05_family_audit) separates Revit access from reporting and rule evaluation.

| Module | Responsibility |
|---|---|
| `preflight.py` | Request configuration before the folder. Exit on cancellation. |
| `configuration.py` | Parse UTF-8 JSON and enforce the versioned policy. |
| `discovery.py` | List regular RFA files in deterministic case-insensitive order. Reject case collisions. Exclude links, subdirectories and four-digit numbered backups. |
| `batch.py` | Assign run and file IDs, process sequentially, preserve a terminal record for every candidate and aggregate inspection totals. |
| `family_reader.py` | Manage document ownership, integrity checks, metadata and the optional inventory callback. |
| `revit_access.py` | Adapt Revit 2024 Application, Document, BasicFileInfo, owner family and category APIs. |
| `inventory.py` | Extract definitions, types and values while the document is open. Return plain records. |
| `standards.py` | Evaluate the configured rules and compute compliance from plain records. |
| `exports.py` | Serialize five CSV tables, full JSON and a final manifest in a new run directory. |

## Document safety

1. Snapshot `Application.Documents`. Compare canonical local paths against open files before hashing. A match is skipped without taking ownership.
2. Hash the source with SHA-256. Read and dispose of `BasicFileInfo.Extract` metadata. Require a current version, a false later-version flag and a format matching the host. Unreadable metadata blocks opening. A known incompatible format is skipped.
3. Repeat the document snapshot, path check and hash immediately before `Application.OpenDocumentFile(path)`. Compare the returned document with protected documents using `Document.Equals`. Never close an existing or uncertain document.
4. Check `IsFamilyDocument`. Record `OwnerFamily.Name` separately from the display fallback `Document.Title`. Missing internal identity remains REVIEW even when a title is available. Keep category display names separate from stable built-in category keys and IDs.
5. Read inventory only inside the owned document lifetime. Close owned documents with `Close(False)` in `finally`, including read failures. No transaction, save, upgrade, reload into a project or assignment to `FamilyManager.CurrentType` is required.
6. After a successful close, compare the remaining count with the latest pre-open count and verify each protected identity is still present. Never call Equals on the closed family. Rehash the file. A changed source, failed post-read hash, uncertain ownership, failed close or failed identity verification stops later processing.

A normal file error can leave the batch running. User cancellation and a safety stop can both produce `BATCH_STOPPED` on pending files. Check the preceding record and operator evidence to distinguish them.

## Revit data boundary

`FamilyManager.Types` and `Parameters` supply the inventory. Use `FamilyParameter.Id.Value`, `IsShared`, `GUID`, `IsInstance`, `IsReadOnly` and `Formula`. Read GUID only for shared parameters. Compare `Definition.GetDataType()` and `GetGroupTypeId()` with `SpecTypeId.String.Text` and `GroupTypeId.IdentityData`. Preserve raw Forge IDs. A definition-file group cannot be inferred from the family UI group.

Read each type with `HasValue` and the storage-specific `AsString`, `AsInteger`, `AsDouble` or `AsElementId`. Convert identified lengths using `UnitUtils` and `UnitTypeId.Millimeters`. Keep other double values in documented internal units. Instance defaults cannot establish placed values. Duplicate parameter keys reject the inventory. Inspect metadata issues and value status before interpreting a blank field.

## Change safely

- Maintain IronPython 2.7 compatibility for runtime files. Keep Revit calls on the host thread and inside the adapter or inventory reader. Never retain document objects in exported records.
- To add a rule, update the validator, evaluator, [policy](CONFIGURATION.md), expected targets and isolated tests together. Cover missing, ambiguous, unavailable and inapplicable data.
- To support another Revit release, verify the API and engine against a separate fixture set before changing the host guard. Keep version rejection and document safety tests.
- For output changes, update the serializer, [contract](EXPORT_CONTRACT.md), examples and consumer checks together. Version incompatible changes and document the migration.
- Follow the [validation procedure](VALIDATION.md) after changes. Record the tested revision and host independently of automated test results.
