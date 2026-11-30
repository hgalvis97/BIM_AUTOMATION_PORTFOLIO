# -*- coding: utf-8 -*-
"""Read-only host category discovery for Revit 2024 / IronPython 2.7."""

from pyrevit import DB


EXCLUDED_CLASS_NAMES = (
    "ElementType", "View", "RevitLinkInstance", "ImportInstance",
    "Group", "AssemblyInstance", "Level", "Grid", "ReferencePlane",
    "SketchPlane", "Sketch", "Material", "GraphicsStyle", "Family",
)


def id_value(element_id):
    """Preserve Revit 2024 64-bit IDs without an Int32 conversion."""
    try:
        return element_id.Value
    except AttributeError:
        return element_id.IntegerValue


def audit_categories():
    """Map stable category IDs to the collector enum and display name."""
    return {id_value(DB.ElementId(category)): (category, name) for category, name in (
        (DB.BuiltInCategory.OST_Doors, "Doors"),
        (DB.BuiltInCategory.OST_Windows, "Windows"),
        (DB.BuiltInCategory.OST_Walls, "Walls"),
        (DB.BuiltInCategory.OST_Floors, "Floors"),
        (DB.BuiltInCategory.OST_Roofs, "Roofs"),
    )}


def supported_categories():
    return {key: entry[1] for key, entry in audit_categories().items()}


def excluded_element_types():
    return tuple(getattr(DB, name) for name in EXCLUDED_CLASS_NAMES if hasattr(DB, name))


def inventory_category(element, excluded_types):
    """Apply the same host-instance scope during discovery and extraction."""
    if isinstance(element, excluded_types) or element.ViewSpecific:
        return None
    category = element.Category
    if category is None or category.CategoryType != DB.CategoryType.Model:
        return None
    if id_value(category.Id) == id_value(DB.ElementId.InvalidElementId):
        return None
    return category


def document_problem(document):
    """Return a product message when the document cannot be scanned."""
    if document is None or not document.IsValidObject:
        return "No active project document."
    if document.IsFamilyDocument:
        return "Family documents are not supported."
    if document.IsLinked:
        return "Linked documents are not supported. Open a host project."
    return None


def scan_model(document, progress_callback=None):
    """Inventory accessible model instances in one collector pass.

    progress_callback(processed) returns False to cancel. Only simple records
    leave this function. Unsupported categories remain visible in inventory.
    An unreadable element makes the result incomplete, never silently clean.
    """
    problem = document_problem(document)
    if problem:
        raise ValueError(problem)

    supported = supported_categories()
    excluded_types = excluded_element_types()
    result = {
        "status": "COMPLETED", "inventory": [], "processed_count": 0,
        "excluded_count": 0, "error_count": 0, "technical_issues": [],
    }
    rows = {}
    collector = None

    def record_problem(stage, error):
        result["status"] = "INCOMPLETE"
        result["error_count"] += 1
        if len(result["technical_issues"]) < 20:
            result["technical_issues"].append(
                "{}: {}".format(stage, type(error).__name__)
            )

    try:
        collector = (
            DB.FilteredElementCollector(document)
            .WhereElementIsNotElementType()
            .WhereElementIsViewIndependent()
        )
        for element in collector:
            if result["processed_count"] % 100 == 0:
                if progress_callback and not progress_callback(
                        result["processed_count"]):
                    result["status"] = "CANCELLED"
                    break
            result["processed_count"] += 1
            try:
                category = inventory_category(element, excluded_types)
                if category is None:
                    result["excluded_count"] += 1
                    continue
                category_key = id_value(category.Id)
                if category_key not in rows:
                    rows[category_key] = {
                        "category_key": category_key,
                        "category_name": supported.get(category_key) or category.Name,
                        "count": 0,
                        "supported": category_key in supported,
                    }
                rows[category_key]["count"] += 1
            except Exception as error:
                record_problem("Element discovery", error)
        if result["status"] != "CANCELLED" and progress_callback:
            if not progress_callback(result["processed_count"]):
                result["status"] = "CANCELLED"
    except Exception as error:
        record_problem("Category scan", error)
    finally:
        if collector is not None:
            collector.Dispose()

    result["inventory"] = sorted(
        rows.values(),
        key=lambda row: (row["category_name"].lower(), row["category_key"]),
    )
    return result
