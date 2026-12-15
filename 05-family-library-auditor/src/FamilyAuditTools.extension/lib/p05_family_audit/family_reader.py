# -*- coding: utf-8 -*-
"""M02 lifecycle orchestration; Autodesk access is supplied by an adapter."""

import hashlib
import os


def path_key(path):
    """Compare local paths consistently, resolving symbolic links when possible."""
    return os.path.normcase(os.path.realpath(os.path.abspath(path))).lower()


def file_hash(path):
    digest = hashlib.sha256()
    with open(path, "rb") as stream:
        while True:
            block = stream.read(1024 * 1024)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def _open_match(path, documents, access):
    target = path_key(path)
    for document in documents:
        document_path = access.document_path(document)
        if document_path and path_key(document_path) == target:
            return True
    return False


def inspect_family(path, access, inventory_reader=None):
    """Open only a confirmed current-version, closed family; never save.

    Returned records contain plain metadata only, not live Revit objects.
    Errors do not prove a file is corrupt: phase and error type are separate.
    """
    result = {"file_name": os.path.basename(path), "scan_status": "ERROR",
              "error_code": "", "phase": "open_document_snapshot",
              "error_type": "", "read_error": "", "close_error": "",
              "file_format": "", "internal_family_name": "", "category_name": "",
              "document_title": "", "display_family_name": "",
              "family_name_source": "NOT_READ", "family_name_status": "NOT_READ",
              "category_key": "", "category_id": "", "category_status": "NOT_READ",
              "opened_by_tool": False, "close_status": "NOT_OPENED",
              "hash_before": "", "hash_after": "", "preservation": "NOT_CHECKED",
              "stop_required": False}
    document, owned, protected = None, False, []
    try:
        protected = list(access.open_documents())
        result["documents_before"] = len(protected)
        if _open_match(path, protected, access):
            result.update(scan_status="SKIPPED_ALREADY_OPEN", error_code="ALREADY_OPEN",
                          preservation="NOT_CHECKED_ALREADY_OPEN")
            return result
        result["phase"] = "hash_before"
        result["hash_before"] = file_hash(path)
        result["phase"] = "version_preflight"
        info = access.file_info(path)
        result["file_format"] = info["format"]
        if (info["is_current"] is not True or info["is_later"] is not False or
                info["format"] != access.host_version):
            result.update(scan_status="SKIPPED_INCOMPATIBLE", error_code="VERSION_NOT_CURRENT")
            return result
        result["phase"] = "before_open_snapshot"
        latest = list(access.open_documents())
        protected.extend(latest)
        if _open_match(path, latest, access):
            result.update(scan_status="SKIPPED_ALREADY_OPEN", error_code="ALREADY_OPEN")
            return result
        result["phase"] = "hash_before_open"
        if file_hash(path) != result["hash_before"]:
            result.update(error_code="FILE_CHANGED_BEFORE_OPEN", preservation="CHANGED",
                          stop_required=True)
            return result
        result["phase"] = "open"
        document = access.open_family(path)
        if document is None:
            result["error_code"] = "FILE_OPEN_ERROR"
            return result
        result["phase"] = "ownership_check"
        if any(access.same_document(document, existing) for existing in protected):
            result.update(scan_status="SKIPPED_ALREADY_OPEN", error_code="OWNERSHIP_NOT_ACQUIRED")
            return result
        owned = True
        result.update(opened_by_tool=True, close_status="PENDING")
        result["phase"] = "metadata_read"
        if not access.is_family(document):
            result["error_code"] = "NOT_FAMILY_DOCUMENT"
            return result
        metadata = access.family_metadata(document)
        for field in ("internal_family_name", "category_name", "category_key",
                      "category_id", "category_status", "document_title",
                      "display_family_name", "family_name_source", "family_name_status"):
            result[field] = metadata[field]
        if inventory_reader is not None:
            result["inventory"] = inventory_reader(document)
        result["scan_status"] = "COMPLETED"
        result["phase"] = "metadata_read"
    except Exception as error:
        result["error_type"] = type(error).__name__
        phase = result["phase"]
        result["error_code"] = {
            "open_document_snapshot": "OPEN_DOCUMENTS_UNAVAILABLE",
            "before_open_snapshot": "OPEN_DOCUMENTS_UNAVAILABLE",
            "hash_before": "FILE_READ_ERROR", "hash_before_open": "FILE_READ_ERROR",
            "version_preflight": "FILE_OPEN_ERROR", "open": "FILE_OPEN_ERROR",
            "ownership_check": "OWNERSHIP_UNCERTAIN",
            "metadata_read": "METADATA_READ_ERROR",
        }.get(phase, "INSPECTION_ERROR")
        if phase == "metadata_read":
            result["read_error"] = result["error_type"]
        if phase == "ownership_check":
            result["close_status"] = "OWNERSHIP_UNCERTAIN"
            result["stop_required"] = True
    finally:
        if owned:
            try:
                # The adapter must call Document.Close(False), never Close().
                if access.close_without_saving(document):
                    result["close_status"] = "CLOSED_WITHOUT_SAVE"
                else:
                    result["close_error"] = "CLOSE_RETURNED_FALSE"
            except Exception as error:
                result["close_error"] = type(error).__name__
            if result["close_error"]:
                result.update(scan_status="ERROR", error_code="CLOSE_FAILED",
                              close_status="FAILED", stop_required=True)
        if owned and not result["close_error"]:
            try:
                remaining = list(access.open_documents())
                # Never call Equals on the closed family. Application.Documents
                # contains distinct documents; protected combines two snapshots.
                preserved = (len(remaining) == len(latest) and
                             all(any(access.same_document(old, now) for now in remaining)
                                 for old in protected))
                result["document_identity_status"] = "PRESERVED" if preserved else "CHANGED"
                if not preserved:
                    result.update(scan_status="ERROR", error_code="DOCUMENT_SET_CHANGED",
                                  phase="document_identity_check", stop_required=True)
            except Exception as error:
                result.update(scan_status="ERROR", error_code="DOCUMENT_SET_UNVERIFIED", stop_required=True,
                              phase="document_identity_check", error_type=type(error).__name__,
                              document_identity_status="UNVERIFIED")
        if result["hash_before"]:
            try:
                result["hash_after"] = file_hash(path)
                if result["hash_before"] != result["hash_after"]:
                    result.update(scan_status="ERROR", error_code="SOURCE_CHANGED",
                                  preservation="CHANGED", stop_required=True)
                elif result["preservation"] != "CHANGED":
                    result["preservation"] = "UNCHANGED"
            except Exception as error:
                result["preservation"] = "HASH_AFTER_UNAVAILABLE"
                result["hash_error"] = type(error).__name__
                result["scan_status"] = "ERROR"
                result["stop_required"] = True
                if not result["error_code"]:
                    result["error_code"] = "HASH_AFTER_ERROR"
    return result
