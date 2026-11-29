# M00 — Repository and environment preflight

Date: 2026-11-29 (America/New_York). Evidence type: local read-only inspection, not Revit integration testing.

## Repository

- Current branch: `main`; HEAD: `8fb8806` at inspection.
- Existing user modification: root `README.md`. Preserved without editing or staging.
- Origin: `https://github.com/hgalvis97/BIM_AUTOMATION_PORTFOLIO.git`; no network freshness check performed.
- Projects 01, 02 and 03 exist. Project 03 contains source and documentation despite historical planning text; its completion has not been assessed.
- Project 01 source reviewed: built-in parameters, instance/type fallback, millimeter conversion, normalized Marks and `output.linkify()` are useful references. Its current helpers collapse several unavailable-data states; do not copy that behavior into the new read-state contract. Its historical tests do not validate Project 04.
- No applicable workspace `AGENTS.md` was found in the searched repository files or immediate parent.

## Environment evidence

| Item | Observation | Limit |
|---|---|---|
| Revit executable | File version `24.3.30.11`; product build `20250516_1515(x64)` | Installed binary evidence, not active-session confirmation |
| pyRevit | `pyrevit env` lists clone version `7.1.0.26319+1907` | Attachment inspection stopped with `Requested registry access is not allowed.` |
| Runtime | User screenshot shows active `IronPython 2 (2712): Custom pyRevit IronPython 2 Engine` | Confirms engine selection; exact runtime patch version not displayed |
| Extension roots | Configuration lists Projects 01, 02 and 03 `src/` paths | Registration observed; actual load status not tested |
| Project 04 registration | Proposed additional root: `04-bim-smart-qa/src/` | Not registered; wait for M01 code |
| Module layout | Target is `SmartQATools.extension/lib/smartqa/` | Import smoke test belongs to M01 |

No installed configuration, runtime, prior tool or model was modified.

## Test model

Created `sample-models/smart-qa-test.rvt` by copying the local `01-bim-model-qa/sample-model/racbasicsampleproject.rvt`. Original left unchanged. Git ignore verification uses:

```powershell
git check-ignore --no-index 04-bim-smart-qa/sample-models/smart-qa-test.rvt
git ls-files -- 04-bim-smart-qa/sample-models
```

The user screenshot shows a project named `smart-qa-test` open with the Autodesk sample title sheet. Its full path is not visible. Category counts remain pending. Do not use historical counts as the baseline. Create controlled defects only in this dedicated copy in later phases.

## Initial prerequisite checklist (historical)

1. Active IronPython 2 (2712) selection is confirmed by screenshot. Active About versions and exact runtime patch version remain unshown; installed versions are recorded above.
2. A project named `smart-qa-test` is visibly open. Use the dedicated copy and leave source samples unchanged.
3. Confirm existing project buttons load, preserving their current extension roots.
4. Authorize the guide's proposed branch `feature/smart-qa-auditor` (an explicit guide choice overriding the default `codex/` prefix). No branch was created; the guide requires branch agreement.
5. Review M00 evidence and explicitly approve M01. M00 remains open until prerequisites are confirmed or appropriately waived.

No commit, push, merge, extension reload or Revit UI automation was performed.

## M00 closure — 2026-11-29

The user confirmed the previous buttons are present, authorized `feature/smart-qa-auditor` and explicitly requested M01. The branch was created from `8fb8806` with existing unrelated changes preserved. M00 is approved; the checklist above records the initial state rather than a current block. The installed IronPython engine subsequently executed fixture checks as 2.7.12 on .NET Framework 4.8. M01 loading in Revit remains a separate pending acceptance test.
