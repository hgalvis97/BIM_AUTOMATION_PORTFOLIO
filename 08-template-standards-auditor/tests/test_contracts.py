# -*- coding: utf-8 -*-
"""M01 contract tests; no Revit, pyRevit or third-party imports."""
from __future__ import unicode_literals

import copy
import json
import os
import sys
import tempfile
import unittest

PROJECT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(PROJECT, "src", "TemplateAuditTools.extension", "lib")
sys.path.insert(0, LIB)
import p08_contracts as contracts


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.standard = contracts.load_standard(
            os.path.join(PROJECT, "config", "template_standard.json"))
        self.inventory = contracts.load_inventory(
            os.path.join(PROJECT, "tests", "fixtures", "synthetic_reference_inventory.json"))

    def invalid(self, value, validator, code):
        before = copy.deepcopy(value)
        with self.assertRaises(contracts.ContractError) as raised:
            validator(value)
        self.assertEqual(code, raised.exception.code)
        self.assertTrue(raised.exception.path.startswith("$"))
        self.assertEqual(before, value)

    def test_existing_inputs_and_provenance_are_preserved(self):
        manual = contracts.load_standard(
            os.path.join(PROJECT, "config", "revit_template_standard.json"))
        self.assertEqual("MANUAL_REPORTED", manual["provenance"])
        self.assertEqual("f19af914-3a22-451e-b58d-4f82c4903b87",
                         manual["project_parameters"][0]["guid"])
        target = contracts.load_inventory(os.path.join(
            PROJECT, "tests", "fixtures", "synthetic_target_inventory.json"))
        self.assertEqual("unsupported", target["filters"][1]["rule_status"])
        self.assertIsNone(target["filters"][1]["rule"])
        self.assertEqual("SYNTHETIC", self.inventory["provenance"])

    def test_validation_does_not_mutate_inputs(self):
        before = copy.deepcopy(self.standard)
        self.assertIs(self.standard, contracts.validate_standard(self.standard))
        self.assertEqual(before, self.standard)

    def test_rejects_unknown_and_missing_fields(self):
        self.standard["unexpected"] = True
        self.invalid(self.standard, contracts.validate_standard, "FIELDS")
        del self.standard["unexpected"]
        del self.standard["templates"]
        self.invalid(self.standard, contracts.validate_standard, "FIELDS")

    def test_rejects_versions_and_wrong_root_types(self):
        self.standard["schema_version"] = "2.0"
        self.invalid(self.standard, contracts.validate_standard, "VALUE")
        self.invalid([], contracts.validate_standard, "TYPE")
        self.standard["schema_version"] = "1.0"
        self.standard["standard_version"] = "1.0.0\n"
        self.invalid(self.standard, contracts.validate_standard, "FORMAT")

    def test_rejects_duplicate_members_at_nested_level(self):
        with self.assertRaises(contracts.ContractError) as raised:
            contracts.loads_standard('{"templates":[{"key":"a","key":"b"}]}')
        self.assertEqual("DUPLICATE_MEMBER", raised.exception.code)

    def test_rejects_malformed_and_nonfinite_json(self):
        for text in ('{', '{"x": NaN}', '{"x": Infinity}', '{"x": -Infinity}'):
            with self.assertRaises(contracts.ContractError) as raised:
                contracts.loads_standard(text)
            self.assertEqual("JSON", raised.exception.code)

    def test_rejects_bom(self):
        with self.assertRaises(contracts.ContractError) as raised:
            contracts.loads_standard(u"\ufeff" + json.dumps(self.standard))
        self.assertEqual("ENCODING", raised.exception.code)

    def test_unicode_names_round_trip_without_case_normalization(self):
        template = self.standard["templates"][0]
        template["name"] = u"RES_Caf\u00e9 Plan "
        template["key"] = template["name"] + "|FloorPlan"
        result = contracts.loads_standard(json.dumps(self.standard, ensure_ascii=False))
        self.assertEqual(template["name"], result["templates"][0]["name"])

    def test_missing_file_and_invalid_utf8_have_clear_errors(self):
        folder = tempfile.mkdtemp(prefix="p08-contracts-")
        filename = os.path.join(folder, "invalid.json")
        try:
            with self.assertRaises(contracts.ContractError) as raised:
                contracts.load_standard(filename)
            self.assertEqual("IO", raised.exception.code)
            with open(filename, "wb") as stream:
                stream.write(b"\xff")
            with self.assertRaises(contracts.ContractError) as raised:
                contracts.load_standard(filename)
            self.assertEqual("ENCODING", raised.exception.code)
        finally:
            if os.path.exists(filename):
                os.remove(filename)
            os.rmdir(folder)

    def test_rejects_duplicate_component_keys(self):
        for collection in contracts.COLLECTIONS:
            standard = copy.deepcopy(self.standard)
            standard[collection].append(copy.deepcopy(standard[collection][0]))
            self.invalid(standard, contracts.validate_standard, "DUPLICATE_KEY")

    def test_rejects_inconsistent_derived_keys(self):
        for collection in contracts.COLLECTIONS:
            standard = copy.deepcopy(self.standard)
            standard[collection][0]["key"] = "wrong"
            self.invalid(standard, contracts.validate_standard, "IDENTITY")

    def test_rejects_blank_or_reserved_component_names(self):
        for name in ("  ", "A|B"):
            standard = copy.deepcopy(self.standard)
            standard["filters"][0]["name"] = name
            self.invalid(standard, contracts.validate_standard, "NAME")

    def test_rejects_scale_boolean_float_zero(self):
        for scale in (True, 100.0, 0):
            standard = copy.deepcopy(self.standard)
            standard["templates"][0]["properties"]["scale"] = scale
            self.invalid(standard, contracts.validate_standard, "TYPE")

    def test_rejects_scale_on_3d_and_missing_plan_scale(self):
        self.standard["templates"][2]["properties"]["scale"] = 100
        self.invalid(self.standard, contracts.validate_standard, "FIELDS")
        del self.standard["templates"][2]["properties"]["scale"]
        del self.standard["templates"][0]["properties"]["scale"]
        self.invalid(self.standard, contracts.validate_standard, "FIELDS")

    def test_rejects_unsorted_duplicate_and_localized_categories(self):
        for categories, code in ((["OST_Walls", "OST_Doors"], "CATEGORIES"),
                                 (["OST_Doors", "OST_Doors"], "CATEGORIES"),
                                 (["Doors"], "FORMAT")):
            standard = copy.deepcopy(self.standard)
            standard["filters"][0]["categories"] = categories
            self.invalid(standard, contracts.validate_standard, code)

    def test_guid_is_canonical_and_not_inferred_from_name(self):
        self.standard["project_parameters"][0]["guid"] = "NOT-A-GUID"
        self.invalid(self.standard, contracts.validate_standard, "FORMAT")
        parameter = self.inventory["project_parameters"][0]
        parameter["key"] = parameter["guid"] = "00000000-0000-0000-0000-000000000001"
        self.assertIs(self.inventory, contracts.validate_inventory(self.inventory))

    def test_observed_wrong_parameter_type_is_valid_inventory(self):
        self.inventory["project_parameters"][0]["data_type"] = "revit:autodesk.spec.aec:length-2.0.0"
        contracts.validate_inventory(self.inventory)
        self.standard["project_parameters"][0]["data_type"] = "revit:autodesk.spec.aec:length-2.0.0"
        self.invalid(self.standard, contracts.validate_standard, "VALUE")

    def test_rejects_rule_semantics_outside_mvp(self):
        self.standard["filters"][0]["rule"]["case_sensitive"] = 0
        self.invalid(self.standard, contracts.validate_standard, "VALUE")
        self.standard["filters"][0]["rule"]["case_sensitive"] = False
        self.standard["filters"][0]["rule"]["kind"] = "and"
        self.invalid(self.standard, contracts.validate_standard, "VALUE")

    def diagnostic(self, kind="template", key=None):
        return {"component_kind": kind, "component_key": key,
                "code": "READ_FAILED", "message": "Fixture extraction failure."}

    def test_accepts_partial_template_read_with_keyed_error(self):
        item = self.inventory["templates"].pop(0)
        self.inventory["extraction_status"] = "partial"
        self.inventory["collection_status"]["templates"] = "partial"
        self.inventory["errors"] = [self.diagnostic(key=item["key"])]
        contracts.validate_inventory(self.inventory)

    def test_rejects_false_complete_document(self):
        self.inventory["collection_status"]["templates"] = "partial"
        self.inventory["errors"] = [self.diagnostic()]
        self.invalid(self.inventory, contracts.validate_inventory, "COMPLETENESS")

    def test_rejects_incomplete_collection_without_diagnostic(self):
        self.inventory["extraction_status"] = "partial"
        self.inventory["collection_status"]["templates"] = "partial"
        self.invalid(self.inventory, contracts.validate_inventory, "COMPLETENESS")

    def test_rejects_collection_error_with_only_component_diagnostic(self):
        self.inventory["extraction_status"] = "partial"
        self.inventory["collection_status"]["templates"] = "error"
        self.inventory["errors"] = [self.diagnostic(key=self.inventory["templates"][0]["key"])]
        self.invalid(self.inventory, contracts.validate_inventory, "COMPLETENESS")

    def test_accepts_failed_collection_with_global_diagnostic(self):
        self.inventory["extraction_status"] = "partial"
        self.inventory["collection_status"]["templates"] = "error"
        self.inventory["templates"] = []
        self.inventory["errors"] = [self.diagnostic()]
        contracts.validate_inventory(self.inventory)

    def test_document_error_requires_error_status_and_matching_key(self):
        self.inventory["errors"] = [self.diagnostic(
            kind="document", key=self.inventory["document_key"])]
        self.invalid(self.inventory, contracts.validate_inventory, "COMPLETENESS")
        self.inventory["extraction_status"] = "error"
        contracts.validate_inventory(self.inventory)
        self.inventory["errors"][0]["component_key"] = "different-document"
        self.invalid(self.inventory, contracts.validate_inventory, "IDENTITY")

    def test_rejects_error_status_without_document_or_all_collection_failures(self):
        self.inventory["extraction_status"] = "error"
        self.invalid(self.inventory, contracts.validate_inventory, "COMPLETENESS")

    def test_unsupported_rule_is_valid_but_cannot_keep_supported_rule(self):
        item = self.inventory["filters"][0]
        item["rule_status"] = "unsupported"
        self.invalid(self.inventory, contracts.validate_inventory, "RULE")
        item["rule"] = None
        contracts.validate_inventory(self.inventory)

    def test_rule_error_requires_diagnostic_and_partial_collection(self):
        item = self.inventory["filters"][0]
        item["rule_status"] = "error"
        item["rule"] = None
        self.invalid(self.inventory, contracts.validate_inventory, "COMPLETENESS")
        self.inventory["extraction_status"] = "partial"
        self.inventory["collection_status"]["filters"] = "partial"
        self.inventory["errors"] = [self.diagnostic(kind="filter", key=item["key"])]
        contracts.validate_inventory(self.inventory)

    def test_empty_complete_inventory_is_valid_input_not_a_conformity_result(self):
        for name in contracts.COLLECTIONS:
            self.inventory[name] = []
        contracts.validate_inventory(self.inventory)

    def test_unicode_duplicate_keys_cannot_bypass_duplicate_detection(self):
        text = '{"name":"first","n' + '\\u0061' + 'me":"second"}'
        with self.assertRaises(contracts.ContractError) as raised:
            contracts.loads_standard(text)
        self.assertEqual("DUPLICATE_MEMBER", raised.exception.code)


if __name__ == "__main__":
    unittest.main()
