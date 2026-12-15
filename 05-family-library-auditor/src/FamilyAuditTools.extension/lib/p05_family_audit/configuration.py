# -*- coding: utf-8 -*-
"""Strict, dependency-free validation of the M00 configuration contract."""

import io
import json
import re

try:
    STRING_TYPES = (basestring,)
except NameError:
    STRING_TYPES = (str,)

SCHEMA_VERSION = "1.0.0"
CHECKS = {
    "parameter_exists": "MISSING_PARAMETER",
    "parameter_is_shared": "NOT_SHARED_PARAMETER",
    "shared_guid_matches": "GUID_MISMATCH",
    "data_type_matches": "WRONG_DATA_TYPE",
    "binding_matches": "WRONG_PARAMETER_SCOPE",
    "family_ui_group_matches": "WRONG_PARAMETER_GROUP",
    "every_type_value_nonblank": "EMPTY_VALUE",
}
GUID_PATTERN = re.compile(
    r"^[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-"
    r"[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$")


class ConfigurationError(ValueError):
    """The standards file cannot safely define a discovery run."""


def _require(condition, message):
    if not condition:
        raise ConfigurationError(message)


def _keys(value, required, location):
    _require(isinstance(value, dict), location + " must be an object.")
    missing = set(required) - set(value)
    unknown = set(value) - set(required)
    _require(not missing, location + " missing keys: " + ", ".join(sorted(missing)))
    _require(not unknown, location + " unknown keys: " + ", ".join(sorted(unknown)))


def _text(value, location):
    _require(isinstance(value, STRING_TYPES) and bool(value.strip()),
             location + " must be nonblank text.")
    _require(value == value.strip(), location + " must not have outer whitespace.")


def validate_standards(data):
    """Validate without mutating data or reading any family file.

    Policy values are deliberately restricted to the supported schema. Names,
    standard IDs, versions and the canonical shared GUID remain configurable.
    """
    _keys(data, ("schema_version", "standard_id", "standard_name",
                 "standard_version", "status", "category_scope",
                 "parameter_definition", "rules"), "configuration")
    for key in ("schema_version", "standard_id", "standard_name",
                "standard_version", "status", "category_scope"):
        _text(data[key], key)
    _require(data["schema_version"] == SCHEMA_VERSION,
             "Unsupported schema_version; expected " + SCHEMA_VERSION + ".")
    _require(data["category_scope"] == "all_selected_input_families",
             "category_scope must apply to all selected input families.")
    definition = data["parameter_definition"]
    _keys(definition, ("parameter_name", "shared_guid", "shared_required",
                       "definition_group", "data_type", "binding",
                       "family_ui_group", "allow_empty", "required_value",
                       "value_scope", "whitespace_policy"), "parameter_definition")
    for key in ("parameter_name", "shared_guid", "definition_group"):
        _text(definition[key], "parameter_definition." + key)
    guid = definition["shared_guid"]
    _require(GUID_PATTERN.match(guid) is not None and
             guid.lower() != "00000000-0000-0000-0000-000000000000",
             "shared_guid must be a nonzero hyphenated GUID.")
    _require(definition["shared_required"] is True, "shared_required must be true.")
    _require(definition["allow_empty"] is False, "allow_empty must be false.")
    supported = {"data_type": "Text", "binding": "type",
                 "family_ui_group": "Identity Data", "required_value": "nonblank",
                 "value_scope": "every_family_type",
                 "whitespace_policy": "trim_before_nonblank_check"}
    for key, expected in supported.items():
        _require(definition[key] == expected,
                 "Unsupported parameter_definition." + key + "; expected " + expected + ".")
    rules = data["rules"]
    _require(isinstance(rules, list) and bool(rules), "rules must be a nonempty array.")
    ids, checks = set(), set()
    for index, rule in enumerate(rules):
        location = "rules[{0}]".format(index)
        _keys(rule, ("rule_id", "check", "failure_finding", "severity"), location)
        for key in ("rule_id", "check", "failure_finding", "severity"):
            _text(rule[key], location + "." + key)
        _require(rule["rule_id"] not in ids, "Duplicate rule_id: " + rule["rule_id"])
        _require(rule["check"] in CHECKS, "Unsupported check: " + rule["check"])
        _require(rule["check"] not in checks, "Duplicate check: " + rule["check"])
        _require(rule["failure_finding"] == CHECKS[rule["check"]],
                 "Incorrect failure_finding for " + rule["check"] + ".")
        _require(rule["severity"] == "ERROR", "Rule severity must be ERROR.")
        ids.add(rule["rule_id"])
        checks.add(rule["check"])
    _require(checks == set(CHECKS), "All seven supported checks are required.")
    return data


def _unique_object(pairs):
    result = {}
    for key, value in pairs:
        _require(key not in result, "Duplicate JSON key: " + key)
        result[key] = value
    return result


def _invalid_constant(value):
    raise ConfigurationError("Non-JSON numeric constant: " + value)


def load_standards(path):
    """Read UTF-8 JSON with optional BOM; reject duplicate/unknown keys."""
    try:
        with io.open(path, "r", encoding="utf-8-sig") as stream:
            data = json.loads(stream.read(), object_pairs_hook=_unique_object,
                              parse_constant=_invalid_constant)
        return validate_standards(data)
    except ConfigurationError:
        raise
    except (IOError, OSError, ValueError, UnicodeError, TypeError) as error:
        raise ConfigurationError("Cannot load standards: {0}".format(error))
