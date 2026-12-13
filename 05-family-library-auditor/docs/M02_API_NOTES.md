# M02 API decisions — Revit 2024

Sources checked: Revit API 2024 reference pages, installed `RevitAPI.xml` for Revit 2024, and installed pyRevit HOST_APP/forms source. No Revit document was opened during implementation. Local API acceptance remains NOT_RUN.

## Version preflight

[BasicFileInfo](https://www.revitapidocs.com/2024/475edc09-cee7-6ff1-a0fa-4e427a56262a.htm) supports basic metadata extraction from RFA as well as project files without opening a full document. Older formats can be read, but some newer/very old storage formats cannot. [Properties](https://www.revitapidocs.com/2024/9c5218bb-1797-6e6b-cfcc-0e90c756dd6d.htm) expose Format and current/later version checks. M02 requires explicit current-version confirmation and disposes the metadata object. An extraction error never falls back to opening the file. Confirm behavior on actual local fixtures before marking Revit-tested.

## Document lifecycle

[Application.OpenDocumentFile(String)](https://www.revitapidocs.com/2024/14826965-b83e-110c-1466-cc7667def9c8.htm) loads a disk document in memory without activating a UI document. M02 uses this string overload for local RFA paths after the version and already-open checks. It does not open project/cloud workflows intentionally, upgrade files or request worksharing changes.

[Document.Close(Boolean)](https://www.revitapidocs.com/2024/5948b03d-5537-33d4-6e38-a8f16d5d6779.htm) can return false or throw; M02 passes False explicitly in finally for newly owned documents. Parameterless Close() can save and is never used. Active/user-owned documents must not be closed. Close failures are errors requiring manual review, and stop subsequent file inspection.

## Metadata and integration boundary

The installed 2024 XML confirms IsFamilyDocument, OwnerFamily, Family.FamilyCategory, Category.BuiltInCategory and ElementId.Value. FamilyCategory display Name is separate from its BuiltInCategory.ToString() key; unknown built-in identity becomes REVIEW rather than a guessed translated key. No FamilyManager, type/parameter value reads, model edits or compliance evaluation are implemented in M02.

The installed pyRevit HOST_APP.app property supplies the application. The command lazily imports the Revit adapter in M02 mode, keeping M01 and pure tests independent of Autodesk imports. The scope is intentionally Revit 2024; other host versions are rejected until verified.

Controlled adapter tests validate orchestration/error paths and explicit method arguments. They do not load Autodesk assemblies or establish that the real API accepts a particular fixture. M02_MANUAL.md specifies the separate local acceptance.

## Empty OwnerFamily.Name observed locally

The first M02 screenshot showed blank owner names. An [Autodesk API discussion](https://forums.autodesk.com/t5/revit-api-forum/saving-family-after-editing-with-familymanager/td-p/5291581) reports the same behavior. [Document.Title](https://www.revitapidocs.com/2024/4cee7916-d799-fc83-daf3-97cb03900b72.htm) is derived from the saved filename and may itself be unavailable; the installed 2024 XML confirms this distinction.

The adapter preserves raw internal_family_name separately from document_title. display_family_name prefers a nonblank owner name; otherwise it uses the title with family_name_source Document.Title and family_name_status REVIEW. No internal name is manufactured from a filename/title. Empty/None values remain unavailable instead of becoming the text None. Both unavailable fields produce an explicit unavailable display and REVIEW. These are interim M02 metadata fields, not changes to the frozen export headers; later exports must preserve the actual internal name's empty/unavailable state.

The first local screenshot verifies only the visible lifecycle/category output. The revised fallback display requires a second live run; no success is inferred from the source correction or pure tests.
