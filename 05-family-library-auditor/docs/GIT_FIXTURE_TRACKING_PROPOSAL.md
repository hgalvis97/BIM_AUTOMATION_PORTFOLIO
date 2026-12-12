# Fixture tracking — applied for staged review

The user authorized the previously proposed fixture exceptions for active development. The root `*.rfa` rule and unrelated global rules remain in place. The project ignore file now reopens only the three sample folders and eleven exact manifest paths. PLAN.md is now a sanitized technical development plan and is no longer ignored. The separate full local context plan remains excluded.

The actual project `.gitignore` contents are:

```gitignore
/05_FAMILY_LIBRARY_AUDITOR_PLAN.md
/outputs/
/sample-models/*
!/sample-models/01-original-families/
/sample-models/01-original-families/*
!/sample-models/01-original-families/Door-Interior-Single-Flush_Panel-Wood.rfa
!/sample-models/01-original-families/Window-Fixed.rfa
!/sample-models/01-original-families/Base Cabinet-Double Door.rfa
!/sample-models/01-original-families/Elbow - PVC - Sch 40.rfa
!/sample-models/01-original-families/Timber.rfa
!/sample-models/02-controlled-test-families/
/sample-models/02-controlled-test-families/*
!/sample-models/02-controlled-test-families/Door-Interior-Single-Flush_Panel-Wood.rfa
!/sample-models/02-controlled-test-families/Window-Fixed.rfa
!/sample-models/02-controlled-test-families/Base Cabinet-Double Door.rfa
!/sample-models/02-controlled-test-families/Elbow - PVC - Sch 40.rfa
!/sample-models/02-controlled-test-families/Timber.rfa
!/sample-models/03-edge-cases/
/sample-models/03-edge-cases/*
!/sample-models/03-edge-cases/invalid-family.rfa
# Private local instructions and context (never part of the Cloud handoff)
AGENTS.md
AGENTS.override.md
CONTEXT.md
00_PORTFOLIO_ROADMAP.md
*MASTER_ROADMAP*
/private/
/personal/
/career/
/.private/
```

## Private resources and exclusions

Existing root private-instruction exclusions were preserved. Root-only master roadmap/private/personal/career folders were added to the root ignore file without removing unrelated global rules. The project also excludes private AGENTS/context files and local private folders. No private instruction, master roadmap, personal or career document is staged. Unrelated tracked AGENTS.md files in other projects are not changed by this project.

The six existing numbered backups, any other sample-model files, temporary/cache/journal files and generated outputs remain ignored. Only exact selected filenames can override the RFA exclusion. Review future changes to those paths and refresh the manifest when their bytes change.

## Publication boundary

Tracking and staging are authorized; commit and push are not. Do not commit until the user approves the final staged changes. Before pushing Autodesk-derived content, confirm actual repository privacy and applicable content-use permissions. Earlier descriptions of the repository as public do not establish redistribution permission. No privacy setting was changed or inferred as approval to publish binaries.

This file keeps its former proposal filename so existing references remain valid. It now records the applied configuration; the prior approval-to-stage requirement has been superseded by the user's finalization request. Publication preparation and cleanup will occur separately.

## Review scope

The prepared resources include the eleven selected fixtures, technical plan, documentation, standards JSON, both shared definitions, CSV matrices/manifest/inventory, four screenshots and ignore rules. Canonical shared definition bytes are unchanged; previously tracked unchanged files remain available in the next commit tree without appearing as changed staged paths.

The active branch remains feature/05-family-library-auditor. No auditor code has been implemented. All actual Revit integration results remain NOT_RUN.

The project `.gitattributes` also marks all sample-model RFA paths `-text` to preserve bytes across operating systems. This includes the deliberately invalid text fixture, which must not undergo automatic line-ending normalization.
