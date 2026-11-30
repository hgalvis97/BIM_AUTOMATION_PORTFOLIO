# -*- coding: utf-8 -*-
"""Pure category-aware rule definitions and evaluators. No Revit imports."""

RULE_SET_VERSION = "1.1"
OPENINGS = ("Doors", "Windows")
HOSTS = ("Walls", "Floors", "Roofs")


def outcome(status, severity="", issue="", detail="", related_ids=None):
    return {"status": status, "severity": severity, "issue": issue,
            "description": detail, "related_element_ids": related_ids or []}


def review(issue, detail):
    return outcome("NOT_EVALUATED", "REVIEW", issue, detail)


def normalize_mark(value):
    """Deterministic Unicode trim/upper; retain interior spaces and zeroes."""
    return unicode(value).strip().upper()


def missing_mark(record, context):
    value = record["parameters"]["Mark"]
    if value["state"] == "EMPTY":
        return outcome("FAIL", "ERROR", "Missing Mark", "Instance Mark is empty.")
    if value["state"] != "VALUE":
        return review("Mark unavailable", value["state"] + ": " + value["detail"])
    return outcome("PASS")


def duplicate_mark(record, context):
    value = record["parameters"]["Mark"]
    if value["state"] == "EMPTY":
        return outcome("SKIPPED", detail="Empty Mark is handled by ID-001.")
    if value["state"] != "VALUE":
        return review("Duplicate check unavailable", "Instance Mark could not be read.")
    key = record["category_key"]
    matches = context["mark_index"].get((key, normalize_mark(value["value"])), [])
    if len(matches) > 1:
        return outcome("FAIL", "WARNING", "Duplicate Mark",
                       "Mark matches {} instances within this category in the host.".format(len(matches)),
                       [element_id for element_id in matches if element_id != record["element_id"]])
    if not context["mark_complete"].get(key, False):
        return review("Uniqueness not established", "Category Mark index is incomplete.")
    return outcome("PASS")


def valid_type(record, context):
    if record["type_state"] == "VALUE":
        return outcome("PASS")
    if record["type_state"] in ("INVALID", "UNRESOLVED"):
        return outcome("FAIL", "ERROR", "Missing type", record["type_detail"])
    return review("Type unavailable", record["type_detail"])


def dimension_available(record, context, parameter):
    value = record["parameters"][parameter]
    if value["state"] == "VALUE":
        return outcome("PASS")
    return review(parameter + " unavailable", value["state"] + ": " + value["detail"])


def dimension_positive(record, context, parameter):
    value = record["parameters"][parameter]
    if value["state"] != "VALUE":
        return outcome("SKIPPED", detail="Availability rule reports unreadable dimension.")
    if value["value"] <= 0:
        return outcome("FAIL", "ERROR", "Invalid " + parameter,
                       parameter + " must be greater than zero.")
    return outcome("PASS")


def get_rules():
    definitions = [
        ("ID-001", "Missing Mark", "Mark", "ERROR", "Non-empty instance Mark", missing_mark, OPENINGS),
        ("ID-002", "Duplicate Mark", "Mark", "WARNING", "Unique normalized Mark within category", duplicate_mark, OPENINGS),
        ("ID-003", "Valid type", "", "ERROR", "Valid and resolvable type", valid_type, OPENINGS + HOSTS),
    ]
    for rule_id, parameter, positive, categories, unit in (
            ("DIM-001", "Width", False, OPENINGS, "mm"),
            ("DIM-002", "Width", True, OPENINGS, "mm"),
            ("DIM-003", "Height", False, OPENINGS, "mm"),
            ("DIM-004", "Height", True, OPENINGS, "mm"),
            ("DIM-005", "Length", False, ("Walls",), "mm"),
            ("DIM-006", "Length", True, ("Walls",), "mm"),
            ("AREA-001", "Area", False, ("Floors", "Roofs"), "m2"),
            ("AREA-002", "Area", True, ("Floors", "Roofs"), "m2")):
        evaluator = dimension_positive if positive else dimension_available
        # Bind defaults now, avoiding the late-binding loop-variable trap.
        def evaluate(record, context, parameter=parameter, evaluator=evaluator):
            return evaluator(record, context, parameter)
        definitions.append((rule_id, parameter + (" positive" if positive else " available"),
                            parameter, "ERROR" if positive else "REVIEW",
                            parameter + (" > 0 " + unit if positive else " is readable and finite"),
                            evaluate, categories))
    return [{"rule_id": rid, "name": name, "supported_categories": categories,
             "parameter_key": parameter, "default_severity": severity,
             "expected_condition": expected, "enabled_by_default": True,
             "scope": "HOST_CATEGORY", "evaluate": evaluate}
            for rid, name, parameter, severity, expected, evaluate, categories in definitions]
