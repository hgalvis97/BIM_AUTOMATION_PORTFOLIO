# Development resource tracking policy

The user requested on 2026-12-12 that development resources not be excluded as private. Privacy review and release cleanup are deferred to official publication preparation. This supersedes earlier privacy-based exclusions for the root and Project 05; no repository visibility setting was changed.

Root and Project 05 ignore rules no longer exclude AGENTS.md, AGENTS.override.md, CONTEXT.md, master-roadmap names or personal/context folders based on privacy. The full numbered Project 05 plan is also eligible for tracking. PLAN.md remains the authoritative current technical plan; 05_FAMILY_LIBRARY_AUDITOR_PLAN.md is historical context and may contain superseded requirements. Future implementation must follow the current plan, configuration and latest validation log.

The complete active Project 05 rules are:

```gitignore
# Development resources are available to local and Cloud work.
# PLAN.md is the current technical plan; the numbered plan is historical reference.
!/PLAN.md
!/05_FAMILY_LIBRARY_AUDITOR_PLAN.md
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
```

The eleven selected fixture paths remain allowed. Six numbered backups and unselected sample files remain excluded, along with outputs, temporary files, caches and unrelated globally ignored model formats. Existing unrelated global rules were not removed. The project .gitattributes preserves exact RFA bytes across operating systems, including the intentionally invalid text fixture.

Changing eligibility does not create a commit, stage a file or push it. Cloud receives resources only after the appropriate commit is explicitly authorized and pushed. Current M02 changes and these ignore adjustments remain local; no new commit or push is authorized by this policy update alone. M00 and M01 are already published on the project branch.

This document retains its former proposal filename to preserve existing links. Earlier proposal/publication restrictions in historical logs describe prior decisions; the current user-directed development policy above takes precedence. Other project ignore files were not changed in this Project 05 adjustment.

Root .gitignore contains explicit development-context negations to override older root-only privacy exclusions in local .git/info/exclude. The technical rules remain later in the root file, so their exclusions still apply inside context directories. Local Git metadata was not edited.
