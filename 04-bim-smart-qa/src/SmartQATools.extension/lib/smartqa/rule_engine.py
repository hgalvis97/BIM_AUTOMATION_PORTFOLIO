# -*- coding: utf-8 -*-
"""Pure audit orchestration with indexed duplicates and coverage accounting."""

from smartqa.qa_rules import RULE_SET_VERSION, normalize_mark, review


def run_audit(records, rules, context, progress_callback=None):
    selected = context["selected_categories"]
    selected_keys = set(row["category_key"] for row in selected)
    if any(record["category_key"] not in selected_keys for record in records):
        raise ValueError("Record outside selected categories.")
    identities = [(r["category_key"], r["element_id"]) for r in records]
    if len(set(identities)) != len(identities):
        raise ValueError("Duplicate instance records.")
    if len(set(rule["rule_id"] for rule in rules)) != len(rules):
        raise ValueError("Duplicate rule IDs.")
    rules = [rule for rule in rules if rule["enabled_by_default"]]
    expected = dict((row["category_key"], row["count"]) for row in selected)
    actual = dict((key, sum(1 for record in records if record["category_key"] == key))
                  for key in selected_keys)
    scope_counts = dict((key, max(expected[key], actual[key])) for key in selected_keys)
    complete = dict((key, context.get("category_complete", {}).get(key, True)
                     and expected[key] == actual[key]) for key in selected_keys)
    mark_complete = dict(complete)
    index = {}
    ordered_records = sorted(records, key=lambda item: (item["category_key"], item["element_id"]))
    for record in ordered_records:
        value = record["parameters"].get("Mark")
        if value is None:
            continue
        key = record["category_key"]
        if value["state"] == "VALUE":
            index.setdefault((key, normalize_mark(value["value"])), []).append(record["element_id"])
        elif value["state"] != "EMPTY":
            mark_complete[key] = False
    rule_context = {"mark_index": index, "mark_complete": mark_complete}
    result = dict((key, context.get(key)) for key in
                  ("audit_id", "audit_timestamp_utc", "model_name", "inventory"))
    result.update({"scope": "HOST_SELECTED_CATEGORIES", "rule_set_version": RULE_SET_VERSION,
                   "profile_name": context.get("profile_name", "Default"),
                   "profile_version": context.get("profile_version", "1"), "selected_categories": selected,
                   "enabled_rule_ids": [r["rule_id"] for r in rules],
                   "audit_status": "COMPLETED" if all(complete.values()) else "INCOMPLETE",
                   "evaluations": [], "findings": [],
                   "technical_issues": list(context.get("technical_issues", []))})
    if not all(complete.values()):
        result["technical_issues"].append("Selected inventory/extraction scope is incomplete or changed.")
    planned = sum(scope_counts[row["category_key"]] * sum(
        1 for rule in rules if row["category_name"] in rule["supported_categories"])
                  for row in selected)
    counts = dict((state, 0) for state in ("PASS", "FAIL", "NOT_EVALUATED", "SKIPPED"))
    evaluated_ids = set()
    cancelled = False
    for record in ordered_records:
        for issue in record["extraction_errors"]:
            result["technical_issues"].append("{}: {}".format(record["element_id"], issue))
        for rule in rules:
            if record["category_name"] not in rule["supported_categories"]:
                continue
            if progress_callback and not progress_callback(len(result["evaluations"]), planned):
                cancelled = True
                break
            try:
                evaluation = dict(rule["evaluate"](record, rule_context))
                if evaluation["status"] not in counts:
                    raise ValueError("Unknown evaluation status")
            except Exception as error:
                evaluation = review("Rule execution unavailable", type(error).__name__)
                result["technical_issues"].append("{} / {}: {}".format(
                    record["element_id"], rule["rule_id"], type(error).__name__))
            value = record["parameters"].get(rule["parameter_key"], {})
            evaluation.update({"element_id": record["element_id"], "category_key": record["category_key"],
                               "category_name": record["category_name"], "rule_id": rule["rule_id"],
                               "parameter": rule["parameter_key"], "expected_condition": rule["expected_condition"],
                               "current_value": value.get("value"), "parameter_source": value.get("source", ""),
                               "read_state": value.get("state", ""), "unit": value.get("unit", ""),
                               "record": record})
            result["evaluations"].append(evaluation)
            counts[evaluation["status"]] += 1
            evaluated_ids.add(record["element_id"])
            if evaluation["status"] in ("FAIL", "NOT_EVALUATED"):
                result["findings"].append(evaluation)
        if cancelled:
            break
    if not cancelled and progress_callback:
        cancelled = not progress_callback(len(result["evaluations"]), planned)
    if cancelled:
        result["audit_status"] = "CANCELLED"
    executed = len(result["evaluations"])
    result["metrics"] = {"scoped_elements": sum(scope_counts.values()), "extracted_elements": len(records),
                         "unprocessed_elements": sum(scope_counts.values()) - len(records),
                         "elements_with_evaluations": len(evaluated_ids),
                         "affected_elements": len(set(f["element_id"] for f in result["findings"])),
                         "planned": planned, "executed": executed, "pending": planned - executed,
                         "evaluation_counts": counts,
                         "severity_counts": dict((severity, sum(1 for f in result["findings"] if f["severity"] == severity))
                                                 for severity in ("ERROR", "WARNING", "REVIEW"))}
    return result
