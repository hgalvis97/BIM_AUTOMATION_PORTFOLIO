# -*- coding: utf-8 -*-
"""Lifecycle policy tests with controlled adapters, not Revit execution."""

import os
import shutil
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(PROJECT_ROOT, "src", "FamilyAuditTools.extension", "lib"))

from p05_family_audit.family_reader import file_hash, inspect_family
from p05_family_audit.revit_access import RevitFamilyAccess


class ControlledAccess(object):
    """Only a lifecycle test double; no claim about Autodesk behavior."""
    host_version = "2024"

    def __init__(self):
        self.documents = []
        self.open_calls, self.close_calls = [], []
        self.info = {"format": "2024", "is_current": True, "is_later": False}
        self.document = object()
        self.info_error = self.open_error = self.read_error = self.close_error = None
        self.family = True
        self.close_result = True

    def open_documents(self):
        return self.documents[:]

    def document_path(self, document):
        return getattr(document, "path", "")

    def same_document(self, first, second):
        return first is second

    def file_info(self, path):
        if self.info_error:
            raise self.info_error
        return self.info

    def open_family(self, path):
        self.open_calls.append(path)
        if self.open_error:
            raise self.open_error
        return self.document

    def is_family(self, document):
        return self.family

    def family_metadata(self, document):
        if self.read_error:
            raise self.read_error
        return {"internal_family_name": "Controlled family", "category_name": "Doors",
                "document_title": "Controlled title", "display_family_name": "Controlled family",
                "family_name_source": "OwnerFamily.Name", "family_name_status": "IDENTIFIED",
                "category_key": "OST_Doors", "category_id": "-2000023",
                "category_status": "IDENTIFIED"}

    def close_without_saving(self, document):
        self.close_calls.append(document)
        if self.close_error:
            raise self.close_error
        return self.close_result


class LifecycleChecks(unittest.TestCase):
    def setUp(self):
        self.outputs = os.path.join(PROJECT_ROOT, "outputs")
        os.makedirs(self.outputs, exist_ok=True)
        self.temp = tempfile.mkdtemp(prefix="m02-check-", dir=self.outputs)
        self.path = os.path.join(self.temp, "synthetic.rfa")
        with open(self.path, "wb") as stream:
            stream.write(b"synthetic lifecycle fixture, not a Revit family")
        self.access = ControlledAccess()

    def tearDown(self):
        assert os.path.realpath(self.temp).startswith(os.path.realpath(self.outputs) + os.sep)
        shutil.rmtree(self.temp)

    def test_closed_family_is_never_compared_after_close(self):
        self.access.documents = [object()]

        def compare(first, second):
            if self.access.close_calls and self.access.document in (first, second):
                raise RuntimeError("closed document")
            return first is second

        self.access.same_document = compare
        result = inspect_family(self.path, self.access)
        self.assertEqual(result["document_identity_status"], "PRESERVED")
        self.assertEqual(result["scan_status"], "COMPLETED")
        self.assertFalse(result["stop_required"])

    def test_extra_document_after_successful_close_stops_batch(self):
        user = object()
        for extra in (self.access.document, object()):
            with mock.patch.object(self.access, "open_documents",
                                   side_effect=[[user], [user], [user, extra]]):
                result = inspect_family(self.path, self.access)
            self.assertEqual(result["error_code"], "DOCUMENT_SET_CHANGED")
            self.assertTrue(result["stop_required"])

    def test_post_close_snapshot_failure_reports_type_and_stops(self):
        with mock.patch.object(self.access, "open_documents",
                               side_effect=[[], [], RuntimeError("private details")]):
            result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "DOCUMENT_SET_UNVERIFIED")
        self.assertEqual(result["error_type"], "RuntimeError")
        self.assertEqual(result["phase"], "document_identity_check")
        self.assertEqual(result["preservation"], "UNCHANGED")
        self.assertTrue(result["stop_required"])

    def test_equal_counts_do_not_hide_replaced_user_document(self):
        original, replacement = object(), object()
        self.access.documents = [original]
        def close(document):
            self.access.documents = [replacement]
            return True
        self.access.close_without_saving = close
        result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "DOCUMENT_SET_CHANGED")
        self.assertTrue(result["stop_required"])

    def test_inventory_failure_still_closes_and_hashes(self):
        def fail(document):
            raise RuntimeError("controlled")
        result = inspect_family(self.path, self.access, fail)
        self.assertEqual(result["error_code"], "METADATA_READ_ERROR")
        self.assertEqual(result["close_status"], "CLOSED_WITHOUT_SAVE")
        self.assertEqual(result["preservation"], "UNCHANGED")

    def test_current_closed_family_is_read_closed_and_hashed(self):
        result = inspect_family(self.path, self.access)
        self.assertEqual(result["scan_status"], "COMPLETED")
        self.assertEqual(result["category_key"], "OST_Doors")
        self.assertEqual(result["close_status"], "CLOSED_WITHOUT_SAVE")
        self.assertEqual(result["preservation"], "UNCHANGED")
        self.assertEqual(self.access.close_calls, [self.access.document])
        self.assertFalse(result["stop_required"])

    def test_already_open_is_never_opened_closed_or_hashed(self):
        self.access.documents = [SimpleNamespace(path=self.path)]
        with mock.patch("p05_family_audit.family_reader.file_hash") as hashing:
            result = inspect_family(self.path, self.access)
        self.assertEqual(result["scan_status"], "SKIPPED_ALREADY_OPEN")
        self.assertEqual(self.access.open_calls + self.access.close_calls, [])
        hashing.assert_not_called()

    def test_document_snapshot_failure_blocks_open(self):
        with mock.patch.object(self.access, "open_documents", side_effect=RuntimeError("snapshot")):
            result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "OPEN_DOCUMENTS_UNAVAILABLE")
        self.assertEqual(self.access.open_calls, [])

    def test_document_path_failure_blocks_open(self):
        self.access.documents = [object()]
        with mock.patch.object(self.access, "document_path", side_effect=RuntimeError("path")):
            result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "OPEN_DOCUMENTS_UNAVAILABLE")
        self.assertEqual(self.access.open_calls, [])

    def test_older_newer_unknown_and_inconsistent_versions_are_never_opened(self):
        for info in ({"format": "2023", "is_current": False, "is_later": False},
                     {"format": "2025", "is_current": False, "is_later": True},
                     {"format": "unknown", "is_current": False, "is_later": False},
                     {"format": "2024", "is_current": False, "is_later": False},
                     {"format": "2024", "is_current": True, "is_later": True}):
            self.access.info = info
            result = inspect_family(self.path, self.access)
            self.assertEqual(result["scan_status"], "SKIPPED_INCOMPATIBLE")
        self.assertEqual(self.access.open_calls + self.access.close_calls, [])

    def test_basic_info_error_never_falls_back_to_open(self):
        self.access.info_error = ValueError("unreadable info")
        result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "FILE_OPEN_ERROR")
        self.assertEqual(result["phase"], "version_preflight")
        self.assertEqual(result["preservation"], "UNCHANGED")
        self.assertEqual(self.access.open_calls + self.access.close_calls, [])

    def test_missing_file_is_file_read_error(self):
        result = inspect_family(os.path.join(self.temp, "missing.rfa"), self.access)
        self.assertEqual(result["error_code"], "FILE_READ_ERROR")
        self.assertEqual(self.access.open_calls, [])

    def test_file_open_error_isolated_without_close(self):
        self.access.open_error = RuntimeError("open failed")
        result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "FILE_OPEN_ERROR")
        self.assertEqual(self.access.close_calls, [])
        self.assertFalse(result["stop_required"])

    def test_none_return_is_not_owned(self):
        self.access.document = None
        result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "FILE_OPEN_ERROR")
        self.assertEqual(self.access.close_calls, [])

    def test_not_family_is_closed_without_reading_family_metadata(self):
        self.access.family = False
        result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "NOT_FAMILY_DOCUMENT")
        self.assertEqual(result["close_status"], "CLOSED_WITHOUT_SAVE")

    def test_metadata_exception_still_closes(self):
        self.access.read_error = RuntimeError("read failed")
        result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "METADATA_READ_ERROR")
        self.assertEqual(result["read_error"], "RuntimeError")
        self.assertEqual(result["close_status"], "CLOSED_WITHOUT_SAVE")

    def test_close_false_or_exception_stops_and_preserves_read_error(self):
        for close_error in (None, ValueError("close failed")):
            self.access.close_result = False
            self.access.close_error = close_error
            self.access.read_error = RuntimeError("read failed")
            result = inspect_family(self.path, self.access)
            self.assertEqual(result["error_code"], "CLOSE_FAILED")
            self.assertEqual(result["read_error"], "RuntimeError")
            self.assertTrue(result["close_error"])
            self.assertTrue(result["stop_required"])

    def test_existing_object_returned_by_open_is_not_closed(self):
        self.access.documents = [self.access.document]
        result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "OWNERSHIP_NOT_ACQUIRED")
        self.assertFalse(result["opened_by_tool"])
        self.assertEqual(self.access.close_calls, [])

    def test_ownership_uncertainty_never_closes_and_stops(self):
        self.access.documents = [object()]
        with mock.patch.object(self.access, "same_document", side_effect=RuntimeError("identity")):
            result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "OWNERSHIP_UNCERTAIN")
        self.assertTrue(result["stop_required"])
        self.assertEqual(self.access.close_calls, [])

    def test_second_snapshot_detects_newly_open_user_document(self):
        with mock.patch.object(self.access, "open_documents",
                               side_effect=[[], [SimpleNamespace(path=self.path)]]):
            result = inspect_family(self.path, self.access)
        self.assertEqual(result["scan_status"], "SKIPPED_ALREADY_OPEN")
        self.assertEqual(self.access.open_calls + self.access.close_calls, [])

    def test_change_before_open_blocks_open(self):
        with mock.patch("p05_family_audit.family_reader.file_hash", side_effect=["first", "second", "second"]):
            result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "SOURCE_CHANGED")
        self.assertEqual(self.access.open_calls, [])
        self.assertTrue(result["stop_required"])

    def test_change_after_read_is_not_completed(self):
        with mock.patch("p05_family_audit.family_reader.file_hash", side_effect=["first", "first", "second"]):
            result = inspect_family(self.path, self.access)
        self.assertEqual(result["scan_status"], "ERROR")
        self.assertEqual(result["error_code"], "SOURCE_CHANGED")
        self.assertTrue(result["stop_required"])

    def test_hash_after_failure_is_not_silently_accepted(self):
        with mock.patch("p05_family_audit.family_reader.file_hash", side_effect=["first", "first", OSError("locked")]):
            result = inspect_family(self.path, self.access)
        self.assertEqual(result["error_code"], "HASH_AFTER_ERROR")
        self.assertEqual(result["preservation"], "HASH_AFTER_UNAVAILABLE")
        self.assertTrue(result["stop_required"])


class AdapterChecks(unittest.TestCase):
    def test_metadata_uses_owner_family_and_stable_category_identity(self):
        built_in = SimpleNamespace(ToString=lambda: "OST_Doors")
        category = SimpleNamespace(Name="Puertas", BuiltInCategory=built_in,
                                   Id=SimpleNamespace(Value=-2000023))
        document = SimpleNamespace(OwnerFamily=SimpleNamespace(Name="Door", FamilyCategory=category),
                                   Title="Different filename")
        database = SimpleNamespace(BuiltInCategory=SimpleNamespace(INVALID=object()))
        access = RevitFamilyAccess(SimpleNamespace(VersionNumber="2024"), database)
        result = access.family_metadata(document)
        self.assertEqual(result["internal_family_name"], "Door")
        self.assertEqual(result["display_family_name"], "Door")
        self.assertEqual(result["family_name_source"], "OwnerFamily.Name")
        self.assertEqual(result["document_title"], "Different filename")
        self.assertEqual(result["category_name"], "Puertas")
        self.assertEqual(result["category_key"], "OST_Doors")
        self.assertEqual(result["category_id"], "-2000023")
        self.assertEqual(result["category_status"], "IDENTIFIED")

    def test_unknown_category_does_not_invent_a_key(self):
        invalid = object()
        category = SimpleNamespace(Name="Custom", BuiltInCategory=invalid,
                                   Id=SimpleNamespace(Value=123))
        document = SimpleNamespace(OwnerFamily=SimpleNamespace(Name="Family", FamilyCategory=category),
                                   Title="Title")
        database = SimpleNamespace(BuiltInCategory=SimpleNamespace(INVALID=invalid))
        access = RevitFamilyAccess(SimpleNamespace(VersionNumber="2024"), database)
        result = access.family_metadata(document)
        self.assertEqual(result["category_key"], "")
        self.assertEqual(result["category_status"], "REVIEW")

    def test_empty_owner_name_uses_title_for_display_without_inventing_internal_name(self):
        category = SimpleNamespace(Name="Doors", BuiltInCategory=object(),
                                   Id=SimpleNamespace(Value=-2000023))
        document = SimpleNamespace(OwnerFamily=SimpleNamespace(Name="", FamilyCategory=category),
                                   Title="Door-Interior-Single")
        database = SimpleNamespace(BuiltInCategory=SimpleNamespace(INVALID=category.BuiltInCategory))
        access = RevitFamilyAccess(SimpleNamespace(VersionNumber="2024"), database)
        result = access.family_metadata(document)
        self.assertEqual(result["internal_family_name"], "")
        self.assertEqual(result["display_family_name"], "Door-Interior-Single")
        self.assertEqual(result["family_name_source"], "Document.Title")
        self.assertEqual(result["family_name_status"], "REVIEW")

    def test_unavailable_name_and_title_are_not_stringified_as_none(self):
        category = SimpleNamespace(Name="Doors", BuiltInCategory=object(),
                                   Id=SimpleNamespace(Value=-2000023))
        document = SimpleNamespace(OwnerFamily=SimpleNamespace(Name=None, FamilyCategory=category),
                                   Title=None)
        database = SimpleNamespace(BuiltInCategory=SimpleNamespace(INVALID=category.BuiltInCategory))
        access = RevitFamilyAccess(SimpleNamespace(VersionNumber="2024"), database)
        result = access.family_metadata(document)
        self.assertEqual(result["internal_family_name"], "")
        self.assertEqual(result["display_family_name"], "")
        self.assertEqual(result["family_name_source"], "UNAVAILABLE")
        self.assertEqual(result["family_name_status"], "REVIEW")

    def test_basic_info_is_disposed_when_metadata_read_fails(self):
        class BrokenInfo(object):
            disposed = False
            @property
            def Format(self):
                raise ValueError("format")
            def Dispose(self):
                self.disposed = True
        info = BrokenInfo()
        database = SimpleNamespace(BasicFileInfo=SimpleNamespace(Extract=lambda path: info))
        access = RevitFamilyAccess(SimpleNamespace(VersionNumber="2024"), database)
        with self.assertRaises(ValueError):
            access.file_info("dummy.rfa")
        self.assertTrue(info.disposed)

    def test_close_adapter_explicitly_passes_false(self):
        document = SimpleNamespace(Close=mock.Mock(return_value=True))
        access = RevitFamilyAccess(SimpleNamespace(VersionNumber="2024"), object())
        self.assertTrue(access.close_without_saving(document))
        document.Close.assert_called_once_with(False)

    def test_adapter_rejects_other_host_version(self):
        with self.assertRaises(ValueError):
            RevitFamilyAccess(SimpleNamespace(VersionNumber="2025"), object())


if __name__ == "__main__":
    unittest.main(verbosity=2)
