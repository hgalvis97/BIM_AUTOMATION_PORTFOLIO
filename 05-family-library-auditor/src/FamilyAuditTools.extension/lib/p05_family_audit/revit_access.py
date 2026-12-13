# -*- coding: utf-8 -*-
"""Revit 2024 adapter. Import only inside a live pyRevit command."""

try:
    text_type = unicode
except NameError:
    text_type = str


class RevitFamilyAccess(object):
    def __init__(self, application, database):
        if application is None:
            raise ValueError("A live Revit application is required.")
        self.application = application
        self.database = database
        self.host_version = text_type(application.VersionNumber)
        if self.host_version != "2024":
            raise ValueError("M02 currently supports the verified Revit 2024 API only.")

    def open_documents(self):
        return list(self.application.Documents)

    def document_path(self, document):
        # Let failures propagate: do not guess ownership from unreadable paths.
        return text_type(document.PathName)

    def same_document(self, first, second):
        return first.Equals(second)

    def file_info(self, path):
        info = self.database.BasicFileInfo.Extract(path)
        try:
            return {"format": text_type(info.Format),
                    "is_current": bool(info.IsSavedInCurrentVersion),
                    "is_later": bool(info.IsSavedInLaterVersion)}
        finally:
            info.Dispose()

    def open_family(self, path):
        return self.application.OpenDocumentFile(path)

    def is_family(self, document):
        return bool(document.IsFamilyDocument)

    def family_metadata(self, document):
        family = document.OwnerFamily
        if family is None:
            raise ValueError("Family document has no OwnerFamily.")
        category = family.FamilyCategory
        if category is None:
            raise ValueError("Family has no FamilyCategory.")
        built_in = category.BuiltInCategory
        known = built_in != self.database.BuiltInCategory.INVALID
        owner_name = family.Name
        title = document.Title
        owner_name = text_type(owner_name) if owner_name is not None else ""
        title = text_type(title) if title is not None else ""
        if owner_name.strip():
            display_name, name_source, name_status = owner_name, "OwnerFamily.Name", "IDENTIFIED"
        elif title.strip():
            display_name, name_source, name_status = title, "Document.Title", "REVIEW"
        else:
            display_name, name_source, name_status = "", "UNAVAILABLE", "REVIEW"
        return {"internal_family_name": owner_name, "document_title": title,
                "display_family_name": display_name, "family_name_source": name_source,
                "family_name_status": name_status,
                "category_name": text_type(category.Name),
                "category_key": text_type(built_in.ToString()) if known else "",
                "category_id": text_type(category.Id.Value),
                "category_status": "IDENTIFIED" if known else "REVIEW"}

    def close_without_saving(self, document):
        return bool(document.Close(False))
