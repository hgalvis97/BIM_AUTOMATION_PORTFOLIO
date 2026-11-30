# -*- coding: utf-8 -*-
"""M02 rule, extraction and button-flow fixtures on installed IronPython.

All Revit DB/UI objects are doubles. Never treat these as live Revit tests.
"""

import sys
sys.path.insert(0, project_root + "/src/SmartQATools.extension/lib")


class Object(object):
    def __init__(self, **values):
        self.__dict__.update(values)


class ElementId(object):
    def __init__(self, value):
        self.Value = value


ElementId.InvalidElementId = ElementId(-1)
DOORS, WINDOWS = -2000023, -2000014
WALLS, FLOORS, ROOFS = -2000011, -2000032, -2000035


class Spec(object):
    def __init__(self, name):
        self.name = name

    def Equals(self, other):
        return self.name == other.name


class Parameter(object):
    def __init__(self, value, storage="String", spec="Length", has_value=True, fail=False):
        self.value = value
        self.StorageType = storage
        self.HasValue = has_value
        self.Definition = Object(GetDataType=lambda: Spec(spec))
        self.fail = fail

    def AsString(self):
        if self.fail:
            raise RuntimeError("Read failure")
        return self.value

    def AsDouble(self):
        return self.AsString()


class Element(object):
    def __init__(self, element_id=1, category=DOORS, parameters=None, type_id=100):
        self.Id = ElementId(element_id)
        self.UniqueId = "uid-{}".format(element_id)
        self.Category = Object(Id=ElementId(category), CategoryType="Model", Name="Localized")
        self.ViewSpecific = False
        self.parameters = parameters or {}
        self.type_id = type_id

    def get_Parameter(self, key):
        return self.parameters.get(key)

    def GetTypeId(self):
        return ElementId(self.type_id)


class ElementType(Element):
    pass


class Document(object):
    IsValidObject, IsFamilyDocument, IsLinked = True, False, False
    Title = u"Fixture <model> & \u00e1"

    def __init__(self, elements, types=None, fail_lookup=False, fail_iteration=False):
        self.elements = elements
        self.types = types or {}
        self.lookups = 0
        self.fail_lookup = fail_lookup
        self.fail_iteration = fail_iteration

    def GetElement(self, element_id):
        self.lookups += 1
        if self.fail_lookup:
            raise RuntimeError("Lookup failure")
        return self.types.get(element_id.Value)


class Collector(object):
    def __init__(self, document):
        self.document = document
        self.category = None

    def OfCategory(self, category):
        self.category = category
        return self

    def WhereElementIsNotElementType(self):
        return self

    def WhereElementIsViewIndependent(self):
        return self

    def __iter__(self):
        for element in self.document.elements:
            if (self.category is None or self.category == element.Category.Id.Value) and not isinstance(element, ElementType):
                yield element
        if self.document.fail_iteration:
            raise RuntimeError("Iterator failure")

    def Dispose(self):
        pass


builtins = Object(ALL_MODEL_MARK="Mark", SYMBOL_FAMILY_NAME_PARAM="Family", SYMBOL_NAME_PARAM="Type",
                  DOOR_WIDTH="DoorWidth", DOOR_HEIGHT="DoorHeight", WINDOW_WIDTH="WindowWidth", WINDOW_HEIGHT="WindowHeight",
                  CURVE_ELEM_LENGTH="Length", HOST_AREA_COMPUTED="Area", ALL_MODEL_INSTANCE_COMMENTS="Comments")
db = Object(ElementId=ElementId, ElementType=ElementType, BuiltInParameter=builtins,
            BuiltInCategory=Object(OST_Doors=DOORS, OST_Windows=WINDOWS,
                                   OST_Walls=WALLS, OST_Floors=FLOORS, OST_Roofs=ROOFS),
            CategoryType=Object(Model="Model"), FilteredElementCollector=Collector,
            StorageType=Object(String="String", Double="Double"),
            SpecTypeId=Object(Length=Spec("Length"), Area=Spec("Area")),
            UnitTypeId=Object(Millimeters="mm", SquareMeters="m2"),
            UnitUtils=Object(ConvertFromInternalUnits=lambda value, unit: value * (304.8 if unit == "mm" else 0.09290304)))
pyrevit = type(sys)("pyrevit")
pyrevit.DB = db
sys.modules["pyrevit"] = pyrevit
from smartqa.element_extractor import read_parameter, extract_element, extract_categories
from smartqa.qa_rules import get_rules, normalize_mark
from smartqa.rule_engine import run_audit


def length(value, **kwargs):
    return Parameter(value, storage="Double", **kwargs)


def type_element(width=3.0, height=7.0):
    return ElementType(parameters={"Family": Parameter(u"Family \u00e1"), "Type": Parameter("Size"),
                                   "DoorWidth": length(width), "DoorHeight": length(height),
                                   "WindowWidth": length(width), "WindowHeight": length(height)})


def instance(element_id, mark="001", category=DOORS, **kwargs):
    return Element(element_id, category, parameters={"Mark": Parameter(mark)}, **kwargs)


def selected(category=DOORS, count=1):
    return {"category_key": category, "category_name": "Doors" if category == DOORS else "Windows", "count": count}


def audit(records, selection=None, **kwargs):
    context = {"selected_categories": selection or [selected(count=len(records))]}
    context.update(kwargs)
    return run_audit(records, get_rules(), context)


def states(result, rule_id):
    return [e["status"] for e in result["evaluations"] if e["rule_id"] == rule_id]


checks = [0]


def check(condition, message):
    assert condition, message
    checks[0] += 1
    print("PASS: " + message)


model = Document([instance(1)], {100: type_element()})
record = extract_element(model, model.elements[0], {})
result = audit([record])
check(result["metrics"]["evaluation_counts"]["PASS"] == 7 and not result["findings"],
      "valid instance passes seven applicable rules")
check(abs(record["parameters"]["Width"]["value"] - 914.4) < 0.000001
      and record["parameters"]["Width"]["source"] == "TYPE", "length conversion and type source")
cache = {}
model.lookups = 0
extract_element(model, instance(1), cache)
extract_element(model, instance(2), cache)
check(model.lookups == 1, "one type lookup for repeated instances")
check(normalize_mark(u"  \u00e1-001  ") == u"\u00c1-001" and normalize_mark("001") != normalize_mark("1")
      and normalize_mark("A B") != normalize_mark("AB"), "Unicode, whitespace and leading-zero normalization")

model = Document([instance(1, " "), instance(2, " ", WINDOWS)], {100: type_element()})
batch = extract_categories(model, [selected(), selected(WINDOWS)])
result = audit(batch["records"], [selected(), selected(WINDOWS)])
check(states(result, "ID-001") == ["FAIL", "FAIL"] and states(result, "ID-002") == ["SKIPPED", "SKIPPED"],
      "empty Marks fail identity and skip duplicates in both categories")
model = Document([instance(1, "QA-X"), instance(2, " qa-x "), instance(3, "QA-X", WINDOWS)], {100: type_element()})
batch = extract_categories(model, [selected(count=2), selected(WINDOWS)])
result = audit(batch["records"], [selected(count=2), selected(WINDOWS)])
duplicates = [f for f in result["findings"] if f["rule_id"] == "ID-002"]
check(len(duplicates) == 2 and all(f["category_key"] == DOORS and f["severity"] == "WARNING" for f in duplicates),
      "same-category duplicates found without cross-category false positives")
check(all(len(f["related_element_ids"]) == 1 for f in duplicates), "related duplicate IDs retained")
model = Document([instance(1, "QA-SAME"), instance(2, "QA-SAME", WINDOWS)], {100: type_element()})
batch = extract_categories(model, [selected(), selected(WINDOWS)])
result = audit(batch["records"], [selected(), selected(WINDOWS)])
check(states(result, "ID-002") == ["PASS", "PASS"], "one door and window with same Mark are unique within category")

broken = instance(4)
broken.parameters["Mark"] = Parameter("x", fail=True)
model = Document([instance(1, "A"), instance(2, "A"), instance(3, "B"), broken], {100: type_element()})
records = extract_categories(model, [selected(count=4)])["records"]
result = audit(records)
check(states(result, "ID-002") == ["FAIL", "FAIL", "NOT_EVALUATED", "NOT_EVALUATED"],
      "incomplete Mark index retains observed duplicates and never falsely passes uniqueness")
missing = instance(1)
missing.parameters = {}
record = extract_element(Document([], {100: type_element()}), missing, {})
check(states(audit([record]), "ID-001") == ["NOT_EVALUATED"], "missing Mark is REVIEW rather than invented empty value")

for state, parameter in (("WRONG_STORAGE", Parameter("3")),
                         ("WRONG_SPEC", length(3, spec="Area")),
                         ("EMPTY", length(3, has_value=False)),
                         ("READ_ERROR", length(3, fail=True)),
                         ("READ_ERROR", length(float("nan"))),
                         ("READ_ERROR", length(float("inf")))):
    check(read_parameter(Element(parameters={"Width": parameter}), "Width", "INSTANCE", True)["state"] == state,
          "explicit length read state: " + state)
missing_type = type_element()
del missing_type.parameters["DoorWidth"]
fallback_instance = instance(1)
fallback_instance.parameters["DoorWidth"] = length(2)
record = extract_element(Document([], {100: missing_type}), fallback_instance, {})
check(record["parameters"]["Width"]["source"] == "INSTANCE" and record["parameters"]["Width"]["state"] == "VALUE",
      "missing type dimension falls back to instance")
record = extract_element(Document([], {100: type_element(0)}), fallback_instance, {})
check(record["parameters"]["Width"]["value"] == 0 and states(audit([record]), "DIM-002") == ["FAIL"],
      "zero type dimension is not hidden by positive instance fallback")
record = extract_element(Document([], {100: type_element(-1)}), instance(1), {})
check(states(audit([record]), "DIM-002") == ["FAIL"], "negative finite dimension fails positivity")
wrong_type = type_element()
wrong_type.parameters["DoorWidth"] = length(3, spec="Area")
record = extract_element(Document([], {100: wrong_type}), fallback_instance, {})
check(record["parameters"]["Width"]["state"] == "WRONG_SPEC" and states(audit([record]), "DIM-002") == ["SKIPPED"],
      "wrong spec is not masked by instance fallback")
record = extract_element(Document([], {100: missing_type}), instance(1), {})
result = audit([record])
check(states(result, "DIM-001") == ["NOT_EVALUATED"] and states(result, "DIM-002") == ["SKIPPED"],
      "unavailable width produces REVIEW and dependent SKIPPED")
record = extract_element(Document([], {100: type_element(float("inf"))}), instance(1), {})
check(states(audit([record]), "DIM-001") == ["NOT_EVALUATED"], "non-finite dimension never becomes PASS")
for type_id, types, fail_lookup, expected in ((-1, {}, False, "FAIL"), (100, {}, False, "FAIL"), (100, {}, True, "NOT_EVALUATED")):
    record = extract_element(Document([], types, fail_lookup), instance(1, type_id=type_id), {})
    check(states(audit([record]), "ID-003") == [expected], "invalid/unresolved/lookup-error type: " + expected)

model = Document([instance(1), instance(2, category=WINDOWS)], {100: type_element()})
batch = extract_categories(model, [selected()])
check(len(batch["records"]) == 1 and batch["records"][0]["category_key"] == DOORS, "native category filtering limits extraction")
batch = extract_categories(model, [selected(count=2)])
result = audit(batch["records"], [selected(count=2)], category_complete=batch["category_complete"])
check(result["audit_status"] == "INCOMPLETE" and result["metrics"]["pending"] == 7
      and states(result, "ID-002") == ["NOT_EVALUATED"], "scope discrepancy keeps pending checks and uncertain uniqueness")
check(result["metrics"]["planned"] == sum(result["metrics"]["evaluation_counts"].values()) + result["metrics"]["pending"],
      "planned evaluations reconcile with status counters and pending work")
batch = extract_categories(Document([instance(1)], {100: type_element()}, fail_iteration=True), [selected()])
check(not batch["category_complete"][DOORS] and batch["technical_issues"], "category iteration failure marks incomplete")
check(extract_categories(model, [selected()], lambda count: False)["cancelled"], "extraction cancellation")
record = extract_element(model, model.elements[0], {})
result = run_audit([record], get_rules(), {"selected_categories": [selected()]}, lambda done, total: False)
check(result["audit_status"] == "CANCELLED" and result["metrics"]["executed"] == 0, "rule evaluation cancellation")


def failing_rule(record, context):
    raise RuntimeError("Controlled evaluator failure")


rules = get_rules()
rules[0]["evaluate"] = failing_rule
result = run_audit([record], rules, {"selected_categories": [selected()]})
check(result["metrics"]["executed"] == 7 and states(result, "ID-001") == ["NOT_EVALUATED"]
      and result["technical_issues"], "rule exception isolated; remaining evaluations continue")


class Output(object):
    def __init__(self):
        self.text = []

    def set_title(self, text):
        pass

    def print_md(self, text):
        self.text.append(text)

    def print_html(self, text):
        self.text.append(text)

    def linkify(self, element_id):
        return '&clt;a&cgt;{}&clt;/a&cgt;'.format(element_id.Value)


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


output = Output()
model = Document([instance(1, ""), instance(2, category=WINDOWS),
                  Element(3, WALLS, {"Length": length(3)}),
                  Element(4, FLOORS, {"Area": length(0, spec="Area")}),
                  Element(5, ROOFS)], {100: type_element()})
pyrevit.revit = Object(doc=model)
pyrevit.forms = Object(ProgressBar=Progress,
                       SelectFromList=Object(show=lambda choices, **kwargs: choices if kwargs.get('multiselect') else choices[0]),
                       alert=lambda *args, **kwargs: True)
pyrevit.coreutils = Object(reverse_html=lambda value: value.replace('&clt;', '<').replace('&cgt;', '>'))
pyrevit.script = Object(get_output=lambda: output)
button = {"__name__": "fixture_button"}
execfile(project_root + "/src/SmartQATools.extension/VDC.tab/Quality Control.panel/Smart QA.pushbutton/script.py", button)
exported_results = []
button['offer_export'] = lambda output, result: exported_results.append(result)
button["main"]()
check(any("Audit Results" in t for t in output.text) and any("ID-001" in t for t in output.text),
      "button flow connects inventory, selection, confirmation, extraction and rules")
check(not any("<model>" in t for t in output.text) and any("&lt;model&gt;" in t for t in output.text),
      "M02 output escapes model-sourced text")
selection = [{"category_key": key, "category_name": name, "count": 1}
             for key, name in ((WALLS, "Walls"), (FLOORS, "Floors"), (ROOFS, "Roofs"))]
batch = extract_categories(model, selection)
result = audit(batch["records"], selection, category_complete=batch["category_complete"])
check(result["metrics"]["planned"] == result["metrics"]["executed"] == 9
      and not states(result, "ID-001") and not states(result, "ID-002"),
      "three applicable checks per wall, floor and roof without opening Mark rules")
check(set((f["element_id"], f["rule_id"], f["severity"], f["unit"]) for f in result["findings"])
      == set([(4, "AREA-002", "ERROR", "m2"), (5, "AREA-001", "REVIEW", "")]),
      "zero floor area fails while unavailable roof area is review")
check(any("Length (mm)" in t and "Area (m2)" in t for t in output.text),
      "mixed audit shows length and area columns")
print("M02 fixture checks passed: {} checks. No live Revit integration was executed.".format(checks[0]))

from System import Guid
from System.IO import File, Path
from smartqa.csv_exporter import HEADERS, write_findings

report = exported_results[0]
linked_model = Object(GetElement=lambda element_id: model.elements[0])
check(button['element_link'](output, linked_model, 5000000000) == '<a>5000000000</a>'
      and button['element_link'](output, Object(GetElement=lambda element_id: None), 1) == '1',
      'report preserves native 64-bit links and falls back when an element is absent')
csv_path = Path.Combine(Path.GetTempPath(), 'smartqa-test-' + str(Guid.NewGuid()) + '.csv')
try:
    report['findings'][0]['record']['family'] = u'Familia \u00e1, "linea"\nsegunda'
    report['findings'][0]['current_value'] = u'  =1+1'
    report['findings'][0]['element_id'] = 5000000000
    count = write_findings(csv_path, report)
    csv_text = File.ReadAllText(csv_path)
    check(count == len(report['findings']) and list(File.ReadAllBytes(csv_path))[:3] == [239, 187, 191]
          and csv_text.startswith(','.join(HEADERS) + '\r\n'), 'CSV contains the complete findings and BOM/schema')
    check(u'"Familia \u00e1, ""linea""\nsegunda"' in csv_text and u'"\'  =1+1"' in csv_text
          and u',5000000000,' in csv_text, 'CSV preserves Unicode, quotes, newlines and long IDs, and escapes formula text')
    try:
        write_findings(csv_path, report)
        raise AssertionError('Unexpected overwrite')
    except IOError:
        pass
    check(File.ReadAllText(csv_path) == csv_text, 'Existing file is preserved without replacement permission')
    header_only = dict(report, findings=[])
    write_findings(csv_path, header_only, replace_existing=True)
    check(File.ReadAllText(csv_path) == ','.join(HEADERS) + '\r\n', 'Confirmed replacement supports header-only CSV')
finally:
    File.Delete(csv_path)
print('M03 report and CSV fixture checks passed.')

# M04: collector order and a cancellation on the last callback are observable.
model = Document([instance(8, 'DUP'), instance(2, 'DUP'), instance(5, 'DUP')], {100: type_element()})
selection = [selected(count=3)]
batch = extract_categories(model, selection)
records = batch['records']
forward = audit(records, selection)
backward = audit(list(reversed(records)), selection)
check(forward['findings'] == backward['findings'] and forward['findings'][0]['related_element_ids'] == [5, 8],
      'findings and related IDs are deterministic across collector orders')
late = run_audit(records, get_rules(), {'selected_categories': selection}, lambda done, total: done < total)
check(late['audit_status'] == 'CANCELLED' and late['metrics']['executed'] == 21,
      'late cancellation suppresses a completed audit even after the last evaluation')
model.elements[0].ViewSpecific = True
batch = extract_categories(model, [selected(count=2)])
check(batch['category_complete'][DOORS] and batch['actual_counts'][DOORS] == 2,
      'detailed extraction applies discovery scope even if the collector returns an excluded instance')
check(any('Processing time:' in text for text in output.text), 'report records processing time')

from smartqa.profiles import DEFAULT_IDS, IDENTITY_IDS, build_profile, parse_profile

model = Document([instance(1, 'DUP'), instance(2, 'DUP')], {100: type_element()})
selection = [selected(count=2)]
records = extract_categories(model, selection)['records']
for name, rule_ids, expected in (('Default', DEFAULT_IDS, 14), ('Identity Only', IDENTITY_IDS, 6),
                                  ('Choose Rules', ('ID-001', 'ID-003'), 4)):
    profile = build_profile(name, rule_ids, ['Doors'])
    result = run_audit(records, profile['rules'], {'selected_categories': selection, 'profile_name': name})
    check(result['metrics']['planned'] == expected and result['profile_name'] == name,
          'profile changes evaluation denominator and retains its name: ' + name)
    if name == 'Choose Rules':
        check(not result['findings'] and not states(result, 'ID-002'), 'disabled Duplicate Mark is not evaluated')

profile = build_profile('Choose Rules', ['AREA-002'], ['Floors'], add_dependencies=True)
check(profile['added_dependencies'] == ['AREA-001'] and len(profile['rules']) == 2,
      'interactive profile supplies required availability rule')

def expect_invalid(data):
    try:
        parse_profile(data, ['Doors'])
    except ValueError:
        return True
    return False


base = {'schema_version': 1, 'name': 'Door Comments', 'rules': ['ID-003'],
        'required_comments': ['Doors']}
check(all(expect_invalid(data) for data in (
    dict(base, schema_version=2), dict(base, rules=['TYPO']),
    dict(base, rules=['ID-003', 'ID-003']), dict(base, rules=['DIM-002']),
    dict(base, required_comments=['Furniture']), dict(base, required_comments=['Doors', 'Doors']),
    dict(base, guid='unsupported'), dict(base, rules=[], required_comments=[]))),
      'custom profiles reject unknown IDs, duplicates, missing dependencies and unsupported fields')
model.elements[0].parameters['Comments'] = Parameter(' ')
profile = parse_profile(base, ['Doors'])
batch = extract_categories(model, selection, comments_categories=profile['comments_categories'])
result = run_audit(batch['records'], profile['rules'], {'selected_categories': selection})
check(states(result, 'TXT-001') == ['FAIL', 'NOT_EVALUATED'],
      'required instance Comments distinguishes blank and unavailable values')
model.elements[0].parameters['Comments'] = Parameter('Checked')
model.elements[1].parameters['Comments'] = length(5)
batch = extract_categories(model, selection, comments_categories=profile['comments_categories'])
result = run_audit(batch['records'], profile['rules'], {'selected_categories': selection})
check(states(result, 'TXT-001') == ['PASS', 'NOT_EVALUATED'],
      'required instance Comments passes text and reviews a storage mismatch')
