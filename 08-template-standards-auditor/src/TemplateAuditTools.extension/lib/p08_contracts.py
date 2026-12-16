# -*- coding: utf-8 -*-
"""Strict v1 contract loading; pure standard library, compatible with Python 2.7 syntax."""
from __future__ import unicode_literals

import io
import json
import re

try:
    STRING_TYPES = (basestring,)
    INTEGER_TYPES = (int, long)
except NameError:
    STRING_TYPES = (str,)
    INTEGER_TYPES = (int,)

COLLECTIONS = ("templates", "filters", "project_parameters")
KIND_COLLECTION = {
    "template": "templates",
    "filter": "filters",
    "project_parameter": "project_parameters",
}
STATUSES = ("complete", "partial", "error")
GUID_PATTERN = re.compile(
    r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\Z"
)
CATEGORY_PATTERN = re.compile(r"OST_[A-Za-z0-9_]+\Z")
VERSION_PATTERN = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+\Z")


class ContractError(ValueError):
    """Validation failure with a stable code and JSON location."""

    def __init__(self, code, path, message):
        self.code = code
        self.path = path
        self.message = message
        ValueError.__init__(self, "{0} at {1}: {2}".format(code, path, message))


def _fail(code, path, message):
    raise ContractError(code, path, message)


def _object(value, fields, path):
    if not isinstance(value, dict):
        _fail("TYPE", path, "Expected an object.")
    if any(not isinstance(key, STRING_TYPES) for key in value):
        _fail("TYPE", path, "Object keys must be strings.")
    actual = set(value)
    expected = set(fields)
    if actual != expected:
        _fail("FIELDS", path, "Missing: {0}; unknown: {1}.".format(
            ", ".join(sorted(expected - actual)), ", ".join(sorted(actual - expected))))


def _string(value, path, name=False):
    if not isinstance(value, STRING_TYPES) or not value:
        _fail("TYPE", path, "Expected a nonempty string.")
    if name and ("|" in value or not value.strip()):
        _fail("NAME", path, "Names cannot be blank or contain the reserved separator.")


def _choice(value, options, path):
    if not isinstance(value, STRING_TYPES) or value not in options:
        _fail("VALUE", path, "Expected one of: {0}.".format(", ".join(options)))


def _pattern(value, pattern, path):
    _string(value, path)
    if pattern.match(value) is None:
        _fail("FORMAT", path, "Invalid canonical identifier.")


def _categories(value, path):
    if not isinstance(value, list) or not value:
        _fail("TYPE", path, "Expected a nonempty category array.")
    for index, category in enumerate(value):
        _pattern(category, CATEGORY_PATTERN, "{0}[{1}]".format(path, index))
    if value != sorted(set(value)):
        _fail("CATEGORIES", path, "Categories must be sorted and unique.")


def _rule(value, path):
    _object(value, ("kind", "parameter", "value", "case_sensitive"), path)
    _choice(value["kind"], ("string_equals",), path + ".kind")
    _choice(value["parameter"], ("ALL_MODEL_INSTANCE_COMMENTS",), path + ".parameter")
    if not isinstance(value["value"], STRING_TYPES):
        _fail("TYPE", path + ".value", "Expected a string, including an empty literal.")
    if value["case_sensitive"] is not False:
        _fail("VALUE", path + ".case_sensitive", "Only false is supported.")


def _template(value, path):
    _object(value, ("key", "name", "view_type", "properties"), path)
    _string(value["name"], path + ".name", name=True)
    _choice(value["view_type"], ("FloorPlan", "ThreeD"), path + ".view_type")
    if value["key"] != value["name"] + "|" + value["view_type"]:
        _fail("IDENTITY", path + ".key", "Template key must equal name|view_type.")
    fields = ("scale", "detail_level") if value["view_type"] == "FloorPlan" else ("detail_level",)
    _object(value["properties"], fields, path + ".properties")
    props = value["properties"]
    _choice(props["detail_level"], ("Coarse", "Medium", "Fine"), path + ".properties.detail_level")
    if "scale" in props:
        scale = props["scale"]
        if isinstance(scale, bool) or not isinstance(scale, INTEGER_TYPES) or scale < 1:
            _fail("TYPE", path + ".properties.scale", "Scale must be a positive integer.")


def _filter(value, path, inventory):
    fields = ["key", "name", "categories", "rule"]
    if inventory:
        fields.append("rule_status")
    _object(value, fields, path)
    _string(value["name"], path + ".name", name=True)
    if value["key"] != value["name"]:
        _fail("IDENTITY", path + ".key", "Filter key must equal its name.")
    _categories(value["categories"], path + ".categories")
    status = value["rule_status"] if inventory else "supported"
    _choice(status, ("supported", "unsupported", "error"), path + ".rule_status")
    if status == "supported":
        _rule(value["rule"], path + ".rule")
    elif value["rule"] is not None:
        _fail("RULE", path + ".rule", "Unsupported/error rules must be null.")


def _parameter(value, path, inventory):
    _object(value, ("key", "guid", "name", "binding", "categories", "data_type"), path)
    _pattern(value["guid"], GUID_PATTERN, path + ".guid")
    if value["key"] != value["guid"]:
        _fail("IDENTITY", path + ".key", "Parameter key must equal its GUID.")
    _string(value["name"], path + ".name", name=True)
    _choice(value["binding"], ("instance", "type"), path + ".binding")
    _categories(value["categories"], path + ".categories")
    _string(value["data_type"], path + ".data_type")
    if not inventory:
        _choice(value["data_type"], ("text",), path + ".data_type")
    elif value["data_type"] != "text" and (
            not value["data_type"].startswith("revit:") or len(value["data_type"]) == 6):
        _fail("FORMAT", path + ".data_type", "Use text or revit:<stable data-type identifier>.")


def _components(data, inventory):
    for collection in COLLECTIONS:
        values = data[collection]
        path = "$." + collection
        if not isinstance(values, list):
            _fail("TYPE", path, "Expected a component array.")
        keys = set()
        for index, value in enumerate(values):
            item_path = "{0}[{1}]".format(path, index)
            if collection == "templates":
                _template(value, item_path)
            elif collection == "filters":
                _filter(value, item_path, inventory)
            else:
                _parameter(value, item_path, inventory)
            if value["key"] in keys:
                _fail("DUPLICATE_KEY", item_path + ".key", "Duplicate component identity.")
            keys.add(value["key"])

def _error_key(kind, key, path):
    if key is None:
        return
    _string(key, path)
    if kind == "project_parameter":
        _pattern(key, GUID_PATTERN, path)
    elif kind == "template":
        parts = key.split("|")
        if len(parts) != 2:
            _fail("IDENTITY", path, "Template diagnostic key must be name|view_type.")
        _string(parts[0], path, name=True)
        _choice(parts[1], ("FloorPlan", "ThreeD"), path)
    elif kind == "filter":
        _string(key, path, name=True)


def _completeness(data):
    statuses = data["collection_status"]
    _object(statuses, COLLECTIONS, "$.collection_status")
    for collection in COLLECTIONS:
        _choice(statuses[collection], STATUSES, "$.collection_status." + collection)
    _choice(data["extraction_status"], STATUSES, "$.extraction_status")
    errors = data["errors"]
    if not isinstance(errors, list):
        _fail("TYPE", "$.errors", "Expected an error array.")
    diagnostics = dict((name, []) for name in COLLECTIONS)
    document_errors = []
    for index, error in enumerate(errors):
        path = "$.errors[{0}]".format(index)
        _object(error, ("component_kind", "component_key", "code", "message"), path)
        kind = error["component_kind"]
        _choice(kind, ("template", "filter", "project_parameter", "document"),
                path + ".component_kind")
        _error_key(kind, error["component_key"], path + ".component_key")
        _string(error["code"], path + ".code")
        _string(error["message"], path + ".message")
        if kind == "document":
            if error["component_key"] not in (None, data["document_key"]):
                _fail("IDENTITY", path + ".component_key", "Document diagnostic key mismatch.")
            document_errors.append(error)
        else:
            diagnostics[KIND_COLLECTION[kind]].append(error)
    for collection in COLLECTIONS:
        status = statuses[collection]
        relevant = diagnostics[collection]
        if status == "complete" and relevant:
            _fail("COMPLETENESS", "$.collection_status." + collection,
                  "A complete collection cannot contain extraction errors.")
        if status != "complete" and not relevant and not document_errors:
            _fail("COMPLETENESS", "$.collection_status." + collection,
                  "Incomplete collections require a diagnostic.")
        if status == "error" and not document_errors and not any(
                item["component_key"] is None for item in relevant):
            _fail("COMPLETENESS", "$.collection_status." + collection,
                  "Collection failure requires a collection-wide diagnostic.")
    for item in data["filters"]:
        if item["rule_status"] == "error" and not document_errors and not any(
                error["component_key"] in (None, item["key"]) for error in diagnostics["filters"]):
            _fail("COMPLETENESS", "$.filters", "A rule error requires an applicable diagnostic.")
    complete = all(statuses[name] == "complete" for name in COLLECTIONS)
    status = data["extraction_status"]
    if status == "complete" and (not complete or errors):
        _fail("COMPLETENESS", "$.extraction_status", "Complete extraction cannot contain failures.")
    if status == "partial" and (complete or document_errors):
        _fail("COMPLETENESS", "$.extraction_status",
              "Partial extraction needs an incomplete collection and no document-wide error.")
    if document_errors and status != "error":
        _fail("COMPLETENESS", "$.extraction_status", "Document-wide errors require error status.")
    if status == "error" and not document_errors and not all(
            statuses[name] == "error" for name in COLLECTIONS):
        _fail("COMPLETENESS", "$.extraction_status",
              "Error extraction requires a document diagnostic or all collections failed.")


def validate_standard(data):
    """Validate without mutating the input; return the original dictionary."""
    fields = ("schema_version", "standard_id", "standard_version", "provenance",
              "templates", "filters", "project_parameters")
    _object(data, fields, "$")
    _choice(data["schema_version"], ("1.0",), "$.schema_version")
    _string(data["standard_id"], "$.standard_id")
    _pattern(data["standard_version"], VERSION_PATTERN, "$.standard_version")
    _choice(data["provenance"], ("SYNTHETIC", "MANUAL_REPORTED", "REVIT_VERIFIED"),
            "$.provenance")
    _components(data, inventory=False)
    return data


def validate_inventory(data):
    """Validate normalized structure, component identities and extraction state."""
    fields = ("schema_version", "document_key", "provenance", "extraction_status",
              "collection_status", "templates", "filters", "project_parameters", "errors")
    _object(data, fields, "$")
    _choice(data["schema_version"], ("1.0",), "$.schema_version")
    _string(data["document_key"], "$.document_key")
    _choice(data["provenance"], ("SYNTHETIC", "REVIT_EXTRACTED"), "$.provenance")
    _components(data, inventory=True)
    _completeness(data)
    return data


def _unique_members(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            _fail("DUPLICATE_MEMBER", "$", "Duplicate JSON member: {0}.".format(key))
        result[key] = value
    return result


def _invalid_constant(value):
    _fail("JSON", "$", "Non-finite JSON number is forbidden: {0}.".format(value))


def _decode(text):
    if not isinstance(text, STRING_TYPES):
        _fail("TYPE", "$", "Expected JSON text.")
    if not isinstance(text, type(u"")):
        try:
            text = text.decode("utf-8")
        except UnicodeError:
            _fail("ENCODING", "$", "Expected UTF-8 JSON.")
    if text.startswith(u"\ufeff"):
        _fail("ENCODING", "$", "UTF-8 BOM is not permitted in contract JSON.")
    try:
        return json.loads(text, object_pairs_hook=_unique_members, parse_constant=_invalid_constant)
    except ContractError:
        raise
    except (ValueError, TypeError, RuntimeError):
        _fail("JSON", "$", "Malformed JSON or excessive nesting.")


def loads_standard(text):
    """Parse JSON text, rejecting duplicate members and non-finite constants."""
    return validate_standard(_decode(text))


def loads_inventory(text):
    return validate_inventory(_decode(text))


def _load(path, loader):
    try:
        with io.open(path, "r", encoding="utf-8") as stream:
            text = stream.read()
    except UnicodeError:
        _fail("ENCODING", "$", "Unable to decode UTF-8 input.")
    except (IOError, OSError, TypeError, ValueError):
        _fail("IO", "$", "Unable to read the requested contract file.")
    return loader(text)


def load_standard(path):
    """Read a standard file without modifying it."""
    return _load(path, loads_standard)


def load_inventory(path):
    """Read a normalized inventory file without modifying it."""
    return _load(path, loads_inventory)
