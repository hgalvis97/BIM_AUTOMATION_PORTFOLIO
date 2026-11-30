# -*- coding: utf-8 -*-
"""M01 behavioral fixtures; no Autodesk API or live Revit session.

Executed by run_ironpython_checks.ps1 with project_root injected into scope.
The pyRevit UI and DB below are test doubles, not integration evidence.
"""

import sys

sys.path.insert(0, project_root + "/src/SmartQATools.extension/lib")


class Object(object):
    def __init__(self, **kwargs):
        self.__dict__.update(kwargs)


class ElementId(object):
    def __init__(self, value):
        self.Value = value


ElementId.InvalidElementId = ElementId(-1)


class Element(object):
    def __init__(self, category_key=-2000023, name=u"Puertas", **kwargs):
        self.Category = Object(Id=ElementId(category_key), Name=name,
                               CategoryType="Model")
        self.ViewSpecific = False
        self.__dict__.update(kwargs)


class ElementType(Element):
    pass


class Group(Element):
    pass


class RevitLinkInstance(Element):
    pass


class ImportInstance(Element):
    pass


class BrokenElement(object):
    ViewSpecific = False

    @property
    def Category(self):
        raise RuntimeError("Controlled category read failure")


class Collector(object):
    last = None

    def __init__(self, document):
        self.document = document
        self.disposed = False
        Collector.last = self

    def WhereElementIsNotElementType(self):
        return self

    def WhereElementIsViewIndependent(self):
        return self

    def __iter__(self):
        for element in self.document.elements:
            if not isinstance(element, ElementType) and not element.ViewSpecific:
                yield element
        if self.document.fail_iteration:
            raise RuntimeError("Controlled iterator failure")

    def Dispose(self):
        self.disposed = True


db = Object(ElementId=ElementId, ElementType=ElementType, Group=Group,
            RevitLinkInstance=RevitLinkInstance, ImportInstance=ImportInstance,
            BuiltInCategory=Object(OST_Doors=-2000023, OST_Windows=-2000014,
                                   OST_Walls=-2000011, OST_Floors=-2000032, OST_Roofs=-2000035),
            CategoryType=Object(Model="Model"), FilteredElementCollector=Collector)
pyrevit = type(sys)("pyrevit")
pyrevit.DB = db
sys.modules["pyrevit"] = pyrevit
from smartqa.model_scanner import scan_model, document_problem, id_value


def doc(elements=None, **kwargs):
    value = Object(IsValidObject=True, IsFamilyDocument=False, IsLinked=False,
                   elements=elements or [], fail_iteration=False,
                   Title=u"Sample <script>alert(1)</script> & QA")
    value.__dict__.update(kwargs)
    return value


def check(condition, message):
    assert condition, message
    print("PASS: " + message)


print("Fixture runtime: " + sys.version)
check(document_problem(None) == "No active project document.", "missing document")
check(document_problem(doc(IsValidObject=False)) is not None, "invalid document")
check(document_problem(doc(IsFamilyDocument=True)) is not None, "family document")
check(document_problem(doc(IsLinked=True)) is not None, "linked document")
check(id_value(ElementId(5000000000)) == 5000000000, "64-bit ID preservation")

annotation = Element(-12, "Annotation")
annotation.Category.CategoryType = "Annotation"
result = scan_model(doc([
    Element(), Element(), Element(-2000014, u"Ventanas"),
    Element(-2000011, u"Muros"), Element(-99, u"Muebles \u00e1"),
    ElementType(), Group(), RevitLinkInstance(), ImportInstance(),
    annotation, Element(Category=None), Element(ViewSpecific=True),
    Element(-1, "Invalid"),
]))
by_key = dict((r["category_key"], r) for r in result["inventory"])
check(result["status"] == "COMPLETED", "mixed inventory completes")
check(by_key[-2000023]["count"] == 2 and by_key[-2000023]["category_name"] == "Doors",
      "localized category identity, counts and accessible group members")
check(by_key[-2000014]["count"] == 1 and by_key[-2000014]["supported"], "window support")
check(by_key[-2000011]["supported"] and not by_key[-99]["supported"],
      "walls are auditable and unsupported model categories remain visible")
check(sum(r["count"] for r in result["inventory"]) == 5,
      "types, annotations, view-specific, containers and invalid categories excluded")
check(result["processed_count"] == result["excluded_count"] + 5,
      "complete discovery counters reconcile")
check(Collector.last.disposed, "collector disposed")
check(scan_model(doc())["inventory"] == [], "empty project has no invented rows")
result = scan_model(doc([BrokenElement(), Element()]))
check(result["status"] == "INCOMPLETE" and result["error_count"] == 1
      and result["inventory"][0]["count"] == 1, "failed read recorded; remaining elements scanned")
result = scan_model(doc([Element()], fail_iteration=True))
check(result["status"] == "INCOMPLETE" and Collector.last.disposed,
      "iterator failure preserves explicit partial state and disposes collector")
result = scan_model(doc([Element()]), lambda processed: False)
check(result["status"] == "CANCELLED" and result["processed_count"] == 0,
      "scan cancellation")
result = scan_model(doc([BrokenElement() for i in range(25)]))
check(result["error_count"] == 25 and len(result["technical_issues"]) == 20,
      "diagnostics bounded without hiding error count")


class Output(object):
    def __init__(self):
        self.text = []

    def set_title(self, title):
        pass

    def print_md(self, text):
        self.text.append(text)

    def print_html(self, text):
        self.text.append(text)


class Progress(object):
    cancelled = False

    def __init__(self, **kwargs):
        pass

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def update_progress(self, *args):
        pass


class Selection(object):
    count = 2
    shown = False

    @staticmethod
    def show(choices, **kwargs):
        Selection.shown = True
        check(all(c.record["supported"] for c in choices),
              "UI exposes only supported choices")
        return choices[:Selection.count]


alerts = []
output = Output()
pyrevit.revit = Object(doc=doc([Element(), Element(-2000014), Element(-99)]))
pyrevit.forms = Object(ProgressBar=Progress, SelectFromList=Selection,
                       alert=lambda text, **kwargs: alerts.append(text))
pyrevit.script = Object(get_output=lambda: output)
button = {"__name__": "fixture_button"}
execfile(project_root + "/src/SmartQATools.extension/VDC.tab/Quality Control.panel/Smart QA.pushbutton/script.py", button)
button["audit_selected"] = lambda *args: None
button["main"]()
check(any("Selected instances:** 2" in t for t in output.text), "two-category confirmation")
check(any("&lt;script&gt;" in t for t in output.text)
      and not any("<script>" in t for t in output.text), "model HTML is escaped")
Selection.count = 1
output.text = []
button["main"]()
check(any("Selected instances:** 1" in t for t in output.text), "single-category confirmation")
Selection.count = 0
output.text = []
button["main"]()
check(any("Selection cancelled or empty" in t for t in output.text)
      and not any("## Selected Categories" in t for t in output.text), "empty selection exits")
pyrevit.revit.doc = doc([Element(-99)])
Selection.shown = False
button["main"]()
check(not Selection.shown and "No auditable categories found" in alerts[-1],
      "unsupported-only project does not open selector")
pyrevit.revit.doc = doc([BrokenElement(), Element()])
Selection.shown = False
button["main"]()
check(not Selection.shown and "Discovery incomplete" in alerts[-1],
      "incomplete inventory cannot be selected")
print("M01 fixture checks passed. No Revit integration was executed.")
