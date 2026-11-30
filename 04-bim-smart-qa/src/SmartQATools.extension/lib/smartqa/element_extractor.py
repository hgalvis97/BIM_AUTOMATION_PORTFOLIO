# -*- coding: utf-8 -*-
"""Read parameters with explicit states; never substitute missing data with zero."""

import math
from pyrevit import DB
from smartqa.model_scanner import (audit_categories, excluded_element_types, id_value,
                                  inventory_category, supported_categories)


def reading(state, value=None, source="", detail=""):
    return {"state": state, "value": value, "source": source, "detail": detail}


def read_parameter(element, parameter_id, source, length=False, area=False):
    try:
        parameter = element.get_Parameter(parameter_id) if element is not None else None
        if parameter is None:
            return reading("MISSING", source=source, detail="Parameter not found.")
        numeric = length or area
        expected = DB.StorageType.Double if numeric else DB.StorageType.String
        if parameter.StorageType != expected:
            return reading("WRONG_STORAGE", source=source, detail="Unexpected storage type.")
        if numeric:
            spec = DB.SpecTypeId.Area if area else DB.SpecTypeId.Length
            if not parameter.Definition.GetDataType().Equals(spec):
                return reading("WRONG_SPEC", source=source, detail="Unexpected measurement spec.")
        if not parameter.HasValue:
            return reading("EMPTY", source=source, detail="Parameter has no value.")
        if numeric:
            value = parameter.AsDouble()
            if math.isnan(value) or math.isinf(value):
                return reading("READ_ERROR", source=source, detail="Non-finite measurement.")
            unit = DB.UnitTypeId.SquareMeters if area else DB.UnitTypeId.Millimeters
            value = DB.UnitUtils.ConvertFromInternalUnits(value, unit)
            if math.isnan(value) or math.isinf(value):
                return reading("READ_ERROR", source=source, detail="Non-finite converted measurement.")
        else:
            value = parameter.AsString()
            if value is None or not unicode(value).strip():
                return reading("EMPTY", value, source, "Text is empty or whitespace.")
        result = reading("VALUE", value, source)
        if numeric:
            result["unit"] = "m2" if area else "mm"
        return result
    except Exception as error:
        return reading("READ_ERROR", source=source, detail=type(error).__name__)


def resolve_type(document, element, type_cache):
    try:
        type_id = element.GetTypeId()
        key = id_value(type_id)
        if key == id_value(DB.ElementId.InvalidElementId):
            return {"type_id": None, "state": "INVALID", "detail": "Invalid type ID."}
        if key not in type_cache:
            element_type = document.GetElement(type_id)
            if element_type is None:
                type_cache[key] = {"type_id": key, "state": "UNRESOLVED",
                                   "detail": "Type ID does not resolve."}
            else:
                data = {"type_id": key, "state": "VALUE", "detail": ""}
                for logical, builtin in (("family", DB.BuiltInParameter.SYMBOL_FAMILY_NAME_PARAM),
                                         ("type_name", DB.BuiltInParameter.SYMBOL_NAME_PARAM)):
                    data[logical] = read_parameter(element_type, builtin, "TYPE")
                # Capture both category mappings; do not retain live API objects.
                for category, prefix in (("Doors", "DOOR"), ("Windows", "WINDOW")):
                    for dimension in ("width", "height"):
                        data[(category, dimension)] = read_parameter(
                            element_type, getattr(DB.BuiltInParameter,
                                                  prefix + "_" + dimension.upper()),
                            "TYPE", length=True)
                type_cache[key] = data
        return type_cache[key]
    except Exception as error:
        return {"type_id": None, "state": "READ_ERROR", "detail": type(error).__name__}


def extract_element(document, element, type_cache, comments_categories=()):
    category_key = id_value(element.Category.Id)
    category_name = supported_categories()[category_key]
    type_data = resolve_type(document, element, type_cache)
    record = {"category_key": category_key, "category_name": category_name,
              "element_id": id_value(element.Id), "unique_id": "", "family": "",
              "type_name": "", "type_id": type_data["type_id"],
              "type_state": type_data["state"], "type_detail": type_data["detail"],
              "parameters": {}, "extraction_errors": []}
    try:
        record["unique_id"] = unicode(element.UniqueId)
    except Exception as error:
        record["extraction_errors"].append("UniqueId: " + type(error).__name__)
    for logical in ("family", "type_name"):
        name_read = type_data.get(logical, reading("MISSING"))
        record[logical] = name_read["value"] if name_read["state"] == "VALUE" else ""
        if name_read["state"] == "READ_ERROR":
            record["extraction_errors"].append(logical + ": " + name_read["detail"])
    if category_name in ("Doors", "Windows"):
        record["parameters"]["Mark"] = read_parameter(
            element, DB.BuiltInParameter.ALL_MODEL_MARK, "INSTANCE")
        dimensions = ("width", "height")
        prefix = "DOOR" if category_name == "Doors" else "WINDOW"
    else:
        dimensions = ()
        if category_name == "Walls":
            record["parameters"]["Length"] = read_parameter(
                element, DB.BuiltInParameter.CURVE_ELEM_LENGTH, "INSTANCE", length=True)
        else:
            record["parameters"]["Area"] = read_parameter(
                element, DB.BuiltInParameter.HOST_AREA_COMPUTED, "INSTANCE", area=True)
    for logical in dimensions:
        value = type_data.get((category_name, logical), reading(
            "READ_ERROR" if type_data["state"] == "READ_ERROR" else "MISSING",
            source="TYPE", detail=type_data["detail"]))
        # Fallback only for absent/empty type data. Keep actual zero/negative
        # values and storage/spec/read errors visible instead of masking them.
        if value["state"] in ("MISSING", "EMPTY"):
            type_read = value
            value = dict(read_parameter(element, getattr(
                DB.BuiltInParameter, prefix + "_" + logical.upper()), "INSTANCE", length=True))
            value["type_attempt"] = type_read
        record["parameters"][logical.title()] = value
    if category_name in comments_categories:
        record["parameters"]["Comments"] = read_parameter(
            element, DB.BuiltInParameter.ALL_MODEL_INSTANCE_COMMENTS, "INSTANCE")
    if record["type_state"] == "READ_ERROR":
        record["extraction_errors"].append("Type: " + record["type_detail"])
    for name, value in record["parameters"].items():
        if value["state"] == "READ_ERROR":
            record["extraction_errors"].append(name + ": " + value["detail"])
    return record


def extract_categories(document, selected, progress_callback=None, comments_categories=()):
    """Collect only selected built-in categories; cache type data per run."""
    records, issues, completeness = [], [], {}
    type_cache = {}
    cancelled = False
    actual_counts = {}
    mapping = audit_categories()
    excluded_types = excluded_element_types()
    examined = 0
    for row in selected:
        key = row["category_key"]
        if key not in mapping:
            raise ValueError("Unsupported audit category.")
        builtin, category_name = mapping[key]
        category_records = []
        collector = None
        complete = True
        try:
            collector = (DB.FilteredElementCollector(document).OfCategory(builtin)
                         .WhereElementIsNotElementType().WhereElementIsViewIndependent())
            for element in collector:
                if progress_callback and not progress_callback(examined):
                    cancelled = True
                    complete = False
                    break
                examined += 1
                try:
                    category = inventory_category(element, excluded_types)
                    if category is None or id_value(category.Id) != key:
                        continue
                    record = extract_element(document, element, type_cache, comments_categories)
                    records.append(record)
                    category_records.append(record)
                except Exception as error:
                    complete = False
                    issues.append("Element extraction: " + type(error).__name__)
        except Exception as error:
            complete = False
            issues.append("Category collection: " + type(error).__name__)
        finally:
            if collector is not None:
                collector.Dispose()
        actual_counts[key] = len(category_records)
        if len(category_records) != row["count"]:
            complete = False
            issues.append("{}: expected {} instances, extracted {}.".format(
                category_name, row["count"], len(category_records)))
        completeness[key] = complete
        if cancelled:
            break
    if not cancelled and progress_callback:
        cancelled = not progress_callback(examined)
    return {"records": records, "technical_issues": issues,
            "category_complete": completeness, "actual_counts": actual_counts,
            "cancelled": cancelled}
