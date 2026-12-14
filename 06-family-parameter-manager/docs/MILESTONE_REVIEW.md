# Project 06 milestone review

Use the final implementation for live checks. M01 contains a preview entry point,
M02 and M03 introduce callable adapters, and M04 connects the write flow to the
button. Study intermediate commits with git show or detached worktrees. Load only
one copy of the extension. Never edit or save a manifest fixture.

## Local setup and evidence

1. Work in a disposable checkout on Windows. Use Revit 2024.3 English with
   pyRevit 7.1 and IronPython 2.7. Add the absolute project **src** directory
   in pyRevit Settings under custom extension directories, reload, open a
   disposable project and locate VDC / Content Tools / Batch Family Parameter Manager.
2. Follow tests/LOCAL_VALIDATION.md and docs/test-environment.md. Copy only needed
   inputs into sample-models/02-working-families. Use a fresh folder for each
   scenario. Set inputs.family_root to sample-models/02-working-families.
   Keep execution.output_root at outputs. Close the working files.
3. Use the exact saved type names and approved codes in config/type_values.csv.
   Keep the header. Quote embedded quotes twice. Supply every type for ADD.
   No real desired codes are shipped. The three UI observations are incomplete.
4. For each write test first run dry_run=true, then set dry_run=false and
   review the newly generated plan. Choose Execute this plan only after checking
   identities, hashes, old values, overwrite flag and requested changes.
   To cancel, close the review or press Cancel. Never promote an unverified copy.
5. Before and after each test run the following from the project in PowerShell.
   Use different log names for each capture. Retain reports locally with SHA,
   date, environment, case IDs, input revision, actual vs expected, and issues.
   Redact paths and data before sharing. Leave unexecuted scenarios NOT_RUN.

```powershell
Import-Csv tests/fixture_manifest.csv | ForEach-Object {
    if ((Get-FileHash -Algorithm SHA256 -LiteralPath $_.relative_path).Hash -ne $_.copy_sha256) {
        throw $_.fixture_id
    }
}
Get-ChildItem sample-models/02-working-families -Recurse -Filter *.rfa |
    Get-FileHash -Algorithm SHA256
```

## M01 — Contract and dry run

Study lib/p06/inputs.py, plan.py, revit.py, script.py and tests/test_plan.py.
BasicFileInfo.Extract precedes Application.OpenDocumentFile. FamilyManager.Types,
FamilyType.HasValue and AsString supply exact values. Definition.GetDataType and
GetGroupTypeId avoid localized labels. Pure decisions separate family eligibility
from individual operations.

1. Run with header only and confirm rejection. Try duplicate rows and traversal.
2. Preview controlled Window with complete coverage, Cabinet with a blank target,
   Door with equal then different text, and controlled Elbow and Timber.
3. Remove a Window row, try an unknown type and leave a working file open.
4. Expect one ADD plus SETs for complete missing definitions, exact NO_CHANGE,
   default SKIP, family conflicts for incomplete coverage or incompatible metadata
   and a protected open document. No transaction or RFA output.
5. Capture 06-m01-preview and rejection screenshots, source hashes and open
   document count. Verify actual Timber metadata locally. Preview does not
   establish writability through an actual transaction.

## M02 — Definition and rollback

Study writer.selected, transact, modify, Revit.add and tests/test_writer.py.
Application.SharedParametersFilename is application-wide. OpenSharedParameterFile
resolves the named group and ExternalDefinition, validated by GUID and Text.
FamilyManager.AddParameter takes GroupTypeId.IdentityData and false for Type.

1. Record the initial Shared Parameters selection. Use one missing-parameter
   working family with complete CSV coverage. Confirm the plan.
2. Inspect Family Types in the verified output and independently check the GUID
   via the API. Expect Text, Type, Identity Data and restored selection.
3. In an authorized disposable local harness only, throw after ADD and inspect
   Transaction.GetStatus and the document after RollBack before Close(false).
   Expect RolledBack, no new parameter, no save and restored selection.
4. Save 06-m02-definition and rollback evidence, document count and hashes.
   No production failure switch exists. Pending or uncertain rollback requires
   stopping and manually checking Revit before retrying.

## M03 — Values and copy verification

Study Revit.assign/save, writer.execute and tests/test_execution.py. Setting
FamilyManager.CurrentType selects the recipient of Set. Transaction.Commit
precedes Document.SaveAs with SaveAsOptions.OverwriteExistingFile=false.
Reopening compares metadata and the entire type map, including preserved text.

1. Request two distinct approved codes on exact existing types. Include an
   unlisted type on a compatible family and a different nonblank value.
2. Run with default preservation then explicitly enable overwrite on fresh inputs.
   Compare actual Family Types after reopening each output with preview.
3. In an isolated harness pre-create the planned destination using a generated
   disposable copy. Expect SAVE_FAILED and unchanged destination. Test reopen
   failure and mismatched values separately. Expect VERIFY_FAILED.
4. Capture 06-m03-types, changes.csv, output/source hashes and failure logs.
   Only COMMITTED_SAVED_VERIFIED counts. Failed verification can leave an
   untrusted file on disk. Isolate it and exclude it from all later inputs.

## M04 — Batch, recovery and repeat

Study batch.py, script.py and tests/test_batch.py. Each owned Document has
its own Transaction. Close(false) discards unsaved work. Cancellation is
cooperative between documents. Reports distinguish operation and lifecycle.

1. Mix valid, controlled conflicting and invalid working inputs. Decline once,
   then confirm, then repeat cancelling between files.
2. Expect earlier verified copies retained, affected families blocked, later
   rows CANCELLED on cancellation. Reconcile changes.csv against all requests.
   A preflight error for an invalid file must leave it unopened.
3. Select outputs/<run-id>/copies as inputs.family_root. Target only satisfied
   rows on verified copies. Expect NO_CHANGE and zero saves. A preserved
   differing request remains SKIP. Restore safe defaults afterwards.
4. Capture 06-m04-summary, both reports, counts and hashes. For SAFETY_STOP
   inspect documents, transaction state and shared selection before restarting.
   No automatic recovery of a Revit crash or failed disk write is provided.

## M05 — Before and after

Study audit.py, tests/test_audit.py and P05_EXPORT_CONTRACT_v1.md. This is an
offline comparison with no Autodesk calls. Document.SaveAs creates a new revision.
Use the originating and reopened hashes to link independent audit runs.

1. Wait for locally validated P05 exports. Audit working inputs and verified
   copies separately with the same standard. Keep original conflicts in lineage.
2. From the project with lib on PYTHONPATH load the two validated manifest
   dictionaries and the exact rule IDs from that standard. Use the example below.
3. Inspect matched file/type targets, revisions and expected values. Only a
   comparable FAIL to PASS is FIXED. Unmatched checks stay unassessed or
   unresolved. Keep OPEN_CONFLICT visible. Capture 06-m05-comparison, both run
   IDs, standard, counts and supporting rows. Synthetic results prove no real fixes.

```python
from p06 import audit
from p06.batch import CHANGES

def dataset(manifest, family_path, finding_path):
    return audit.index(manifest, audit.read(family_path, audit.FAMILIES),
                       audit.read(finding_path, audit.FINDINGS))

# before and after are dataset() results. Use one P06 run per comparison.
changes = audit.read(changes_path, ','.join(CHANGES.split()))
results = audit.compare(before, after, changes, selected_rule_ids)
```

## M06 — Acceptance and handoff

Study README.md, tests/test_acceptance.py, expected_results.csv and the
M00 fixture manifest. Reconcile FamilyManager metadata, Transaction status,
SaveAs and reopened Document evidence independently.

1. Run the standalone suite, then validate T01–T27 in milestone order. Log
   live results separately from adapters. Recheck all 13 resources.
2. Use five fresh original-derived working families with complete approved
   assignments that actually require changes. Expect five verified copies.
   Test controlled negatives separately. Compare elapsed manual and automated
   work on the same five only after measuring both.
3. Save 06-m06-summary, preservation logs, report totals, open issues and a
   short audit, preview, confirmation, verified output and re-audit recording
   when evidence exists. State denominator and separate setup and review time.
   No live acceptance, measured savings, screenshots or demo are claimed yet.
