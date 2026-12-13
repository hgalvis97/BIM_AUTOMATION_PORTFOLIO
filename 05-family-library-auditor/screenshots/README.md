# M00 screenshot evidence

These four user-supplied preparation screenshots were reviewed for visible technical content and unnecessary personal information. They support only the visible state, not independently verified saved metadata or executed audit results.

| File | Visible evidence | Limit |
|---|---|---|
| [06-compliant-door-content-code.png](06-compliant-door-content-code.png) | 24-inch by 80-inch type; Portfolio_ContentCode = DOOR-INT-2480 under Identity Data | Does not prove every type, shared GUID or saved state |
| [07-window-missing-parameter.png](07-window-missing-parameter.png) | No Portfolio_ContentCode in the visible list | Complete parameter absence requires independent inspection |
| [08-cabinet-empty-parameter.png](08-cabinet-empty-parameter.png) | Visible 36-inch type has a blank Portfolio_ContentCode | Does not prove shared GUID/scope or all types |
| [09-elbow-incorrect-parameter-binding.png](09-elbow-incorrect-parameter-binding.png) | Shared parameter, Text, Identity Data, Instance selected | Does not prove final save or GUID |

Timber GUID evidence and a complete type inventory remain pending. Screenshots numbered 01–05 are not available in the project and are not required to fabricate or block M00 technical staging; their subjects can be captured later if useful. All Revit integration results remain NOT_RUN.

## M01 local discovery evidence

[10-m01-controlled-family-discovery.png](10-m01-controlled-family-discovery.png) shows the loaded button in Revit 2024.3, seven validated configuration checks, five sorted candidates and six excluded backups. This verifies the observed discovery summary only. Other local M01 cases and all family-reading/auditing integration remain pending; see [validation log](../docs/VALIDATION_LOG.md).

[11-m01-invalid-family-discovery.png](11-m01-invalid-family-discovery.png) confirms one candidate (invalid-family.rfa) and zero backups in the edge-case folder. This is filename discovery, not file-opening or validity verification.

[12-m01-empty-folder-discovery.png](12-m01-empty-folder-discovery.png) confirms zero candidates and zero backups for outputs/m01-empty, with the normal empty-folder message and no visible error.

[13-m01-unsupported-schema-rejected.png](13-m01-unsupported-schema-rejected.png) shows the expected unsupported-schema alert in Revit 2024.3. Both cancellation results are user-reported and have no screenshot. See the validation log for the exact M01 acceptance scope.

## M02 first inspection evidence

[14-m02-first-inspection-empty-family-name.png](14-m02-first-inspection-empty-family-name.png) records four complete lifecycle/category rows and a clipped window row. It also exposes empty Family display values. A source-labelled document-title fallback was implemented afterward; its live result is pending. Final document counts are not visible.

[15-m02-name-provenance-and-document-count.png](15-m02-name-provenance-and-document-count.png) shows corrected title provenance for elbow, Timber and window, explicit unavailable owner names, CLOSED_WITHOUT_SAVE / UNCHANGED, and application counts 2 before / 2 after. Corrected door/cabinet name fields are clipped.

[16-m02-invalid-family-blocked-at-preflight.png](16-m02-invalid-family-blocked-at-preflight.png) shows FILE_OPEN_ERROR at version_preflight, NOT_OPENED, UNCHANGED and document counts 2 / 2 for the intentional invalid fixture.
