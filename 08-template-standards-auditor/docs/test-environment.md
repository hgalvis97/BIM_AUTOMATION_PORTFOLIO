# Manual test environment

M00 incomplete. Automation integration: NOT_RUN.

## Observed and reported

reference.rvt was created from DefaultMetric.rte and copied into sample-models.
The initial copy was verified by SHA-256.
Screenshots showed Level 1=0 mm and Level 2=2800 mm. User reported interior/exterior types.
Final names, widths, placed instances, full constraints and persisted model state have not
been independently verified. Chat screenshots have not been added as repository evidence.
The RVT remains in progress; its hash proves bytes only. Recent in-memory edits may not yet
be saved to this copy. No target, shared definition, final screenshots or actual expected
matrix is supplied. Synthetic JSON was invented, not extracted.

## Remaining manual activities

1. Confirm the open document is worktree sample-models/reference.rvt. Save, close and refresh
   hashes. Preserve the original source outside the worktree.
2. Create RES_ARCH_Floor_Plan and RES_ARCH_Construction_Plan (FloorPlan), plus RES_COORD_3D
   (ThreeD). Proposed plan scales 100/50; detail Medium/Fine/Fine. Verify Include controls
   and settings before recording them as actual.
3. Create RES_Doors_QA and RES_Walls_Exterior. Proposed Comments equals REVIEW/EXT with
   Doors/Walls categories. Confirm availability/support/case behavior locally. Record
   graphical overrides/template applications manually (outside automated v1 scope).
4. Review Project 05 shared definition without editing it. Decide reuse or a separate
   project-level definition; record actual name, GUID, text type, binding, categories and
   parameter group. Synthetic GUID is not an approved actual definition.
5. Capture controls, filter definitions/overrides and binding. Add reviewed screenshots.
6. Finalize/save/close reference; create independent target.rvt. Introduce one deviation at
   a time; record before/after and preserve reference.
7. Minimum actual cases: missing template, changed scale, missing/modified filter and
   binding/category mismatch. Separate disposable variants cover missing/wrong-GUID
   parameter when combined edits would hide findings.
8. Add a separate real standard with REVIT_VERIFIED provenance after reconciliation and
   an actual-model expected matrix. Preserve synthetic regression inputs unchanged.
9. Refresh sizes/hashes after saving/closing. Confirm artifacts support Project 09.
10. Execute REVIT_INTEGRATION.md only after auditor code is available.

Two floors and door/window/cabinet/PVC elbow/timber content are optional extensions.
Preserve original family libraries; they do not block the v1 MVP.

## Tracking

Allowlist only sample-models/reference.rvt and target.rvt. Other fixtures need review.
Project attributes store raw binary contents; no LFS. Backups, journals, caches, outputs and
private context stay excluded. Review future sizes before staging.
Manifest is a snapshot: refresh after byte changes. Missing entries have blank size/hash.
