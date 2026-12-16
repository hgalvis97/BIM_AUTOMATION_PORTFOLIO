# Project 08 - Revit Template Standards Auditor

Technical plan v5.0, 2026-12-13.
Branch: feature/08-template-standards-auditor.
Common baseline: main eff18a9e51e9cf2c93b51d16c688ef74e699e1bc.
Environment: Revit 2024.3, English UI, pyRevit 7.1, IronPython, Windows.
Status: original Cloud M01-M05 code recovered from b375462; local Revit acceptance NOT_RUN.
This technical plan supersedes earlier local planning documents.

## Scope

Read-only inventory/comparison/CSV reporting: View Templates (type, controlled scale/detail),
View Filters (categories and one supported rule), shared project parameters (GUID, name,
binding, categories and text type). docs/data-contract.md is normative v1.0.
System families, additional residential content, graphics/filter associations, complex rules,
units, schedules and direct RTE auditing are optional extensions outside MVP acceptance.

## Parallel delivery and milestones

Cloud uses synthetic inputs while local Revit preparation continues.
Synthetic reference inventories are not exports of reference.rvt.
Implementation and verification remain separate states.

| Milestone | Work | Acceptance criteria | Evidence |
|---|---|---|---|
| M00-A | Cloud resources | Contracts, synthetic inputs/oracles, manifest, handoff | Static packaging checks, staged diff |
| M00-B | Actual fixtures | Three templates, two filters, one shared parameter, target deviations | Settings screenshots, saved/closed hashes, manual expected matrix |
| M01 | Load/validate contracts | Reject wrong versions/types, duplicate members/keys, invalid identities and inconsistent completeness | Exact pure test commands/results, runtime and SHA |
| M02 | Compare/export | Exact synthetic oracle; correct CSV round-trip/nulls; deterministic output and error semantics | Meaningful pure tests, no Revit imports |
| M03 | Template/filter adapter | UI-matched settings/controls, categories and rule normalization; unsupported visible | Local Revit execution and field-by-field screenshots |
| M04 | Shared binding adapter | Exact GUID/name/type/binding/categories; same-name wrong-GUID cases | Pure cases plus local definition/binding evidence |
| M05 | pyRevit integration | Actual target matches oracle; cancellation/errors safe; deterministic and read-only | Local reports, before/after hashes and modification-state checks |
| M06 | Acceptance/09 handoff | Claims linked to evidence; compatible versioned artifacts and declared limitations | Completed matrix, reports, fixture/config revisions |

M00-B manual preparation is reported complete; independent setting reconciliation and auditor integration remain pending. M01: IMPLEMENTED and PURE_TESTED (29 tests, CPython 3.12.3); M02-M06 pending; IronPython and Revit integration NOT_RUN.
M00-A checks establish packaging only, not PURE_TESTED or REVIT_TESTED.
Recommended initial Cloud task: M01/M02. Further milestones need explicit task scope.

## Planned architecture

Single entrypoint:
src/TemplateAuditTools.extension/VDC.tab/Content Tools.panel/Revit Template Standards Auditor.pushbutton/script.py
Use uniquely prefixed library modules for validation, normalization, comparison, reporting
and extraction. Pure modules must not import Autodesk or pyRevit.
IronPython-compatible syntax/standard library: no f-strings, pathlib or CPython-only runtime
dependencies. Keep development tooling separate. Ask before dependencies/architecture changes.
Verify View.IsTemplate, ViewType, scale/detail, controlled parameters, ParameterFilterElement
and Document.ParameterBindings in Revit 2024 before claiming support.
Normalize transient IDs to stable built-in identifiers/shared GUIDs.
Default to active-document read-only extraction and JSON standards. Additional file opening
is optional: close only documents opened by the tool and never save.
No write Transactions belong in the auditor.

## Workflow and publication

Prepare -> Build -> Test -> Commit -> Document -> Learn.
Track IMPLEMENTED, STATIC_CHECKED, PURE_TESTED, REVIT_TESTED and PUBLISHED separately.
Record environment, SHA, fixtures, expected/actual and evidence.
Modify only Project 08; preserve other worktrees and branches.
Allowlist selected technical RVTs and store raw binary objects without LFS for current size.
Keep backups/private context/outputs excluded.
Local implementation is now authorized. Work remains limited to the active milestone.
Do not commit, push, merge, rebase or switch branches without explicit authorization.
Project 09 uses independent write copies with approved conflicts, transactions/rollback,
idempotency and re-auditing. Do not implement Project 09 here.

## Manual fixture update - 2026-12-15

Reference/target are saved and closed. Six deviations are recorded in docs/test-environment.md.
The candidate real standard uses MANUAL_REPORTED provenance and Portfolio_ContentCode GUID
f19af914-3a22-451e-b58d-4f82c4903b87; it is separate from synthetic regression configuration.
The manual oracle has 35 scoped rows, not an exhaustive inventory of default Revit extras.
Selected screenshots and an unchanged copy of the shared definition are packaged.
M00 integration acceptance still requires independent reconciliation and local execution.

## Local development checkpoint

The user moved all remaining development to local execution.
Remote branches were fetched and inspected; no Project 08 implementation was found beyond
the fixture preparation commits. M01 was implemented locally without altering those inputs.
See docs/m01-validation.md. Stop at the milestone boundary before starting M02.
Commits/pushes for reviewed Project 08 work are authorized; merges/branch changes remain
subject to explicit authorization. Record runtime limitations separately.

## Authoritative Cloud recovery checkpoint

Project08.bundle was supplied after the local continuation started.
It contains the original M01-M06 delivery through b375462. Runtime code is now recovered
from that delivery; see docs/cloud-bundle-import.md and MILESTONE_REVIEW.md.
Earlier statements that no Cloud implementation was found describe the checkout before
this bundle was supplied, not the current delivered scope.
M01/M02 pure tests are Cloud-reported; M03-M05 are implemented but not Revit-accepted.
M06 is blocked on actual local runs. Focus now on execution/evidence, not reimplementation.
The active loader is p08_contract.py; p08_contracts.py is retained historical local work.

## Real reference acceptance checkpoint

The first actual Revit run is preserved as tests/evidence/revit-reference-01/.
R01 configured template checks passed; R03/R05/R07 acceptance failed.
Counts: 10 PASS, 2 MISSING, 7 EXTRA, 1 NOT_EVALUATED, 0 MISMATCH, 0 ERROR.
See docs/revit-reference-01.md. Target and repeatability tests remain NOT_RUN.
Investigate model identity/content and the unsupported door rule before reference acceptance.
