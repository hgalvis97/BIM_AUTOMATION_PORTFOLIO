"""Read-only DB adapter. DB is supplied by the pyRevit command."""
from __future__ import unicode_literals

from p08_contract import COLLECTIONS, component, require


def snapshot(label):
    # An unvisited collection cannot establish absence.
    data = dict(schema_version='1.0', document_key=label, provenance='REVIT_EXTRACTED',
                extraction_status='partial', errors=[],
                collection_status=dict.fromkeys(COLLECTIONS, 'error'))
    for collection in COLLECTIONS:
        data[collection] = []
    return data


def problem(data, kind, key, code, message):
    data['errors'].append(dict(component_kind=kind, component_key=key,
                               code=code, message=message))
    data['collection_status'][kind + 's'] = 'partial' if key else 'error'


def categories(items):
    values = sorted(set(c.BuiltInCategory.ToString() for c in items))
    require(values and all(v.startswith('OST_') for v in values),
            'Unresolved built-in category')
    return values


def template(db, view, view_type):
    included = set(i.Value for i in view.GetTemplateParameterIds())
    included.difference_update(i.Value for i in view.GetNonControlledTemplateParameterIds())
    required = [db.BuiltInParameter.VIEW_DETAIL_LEVEL]
    if view_type == 'FloorPlan':
        required.append(db.BuiltInParameter.VIEW_SCALE)
    require(all(db.ElementId(p).Value in included for p in required),
            'Property outside template control')
    props = dict(detail_level=view.DetailLevel.ToString())
    if view_type == 'FloorPlan':
        props['scale'] = view.Scale
    return dict(key=view.Name + '|' + view_type, name=view.Name,
                view_type=view_type, properties=props)


def simple_rule(db, element_filter):
    # Revit 2024.3 UI emits a single-child AND around these simple rules.
    logical_and = getattr(db, 'LogicalAndFilter', None)
    depth = 0
    while logical_and is not None and isinstance(element_filter, logical_and):
        children = list(element_filter.GetFilters())
        if element_filter.Inverted or len(children) != 1 or depth >= 16:
            return None
        element_filter = children[0]
        depth += 1
    if not isinstance(element_filter, db.ElementParameterFilter) or element_filter.Inverted:
        return None
    rules = list(element_filter.GetRules())
    if len(rules) != 1 or not isinstance(rules[0], db.FilterStringRule):
        return None
    rule = rules[0]
    comments = db.ElementId(db.BuiltInParameter.ALL_MODEL_INSTANCE_COMMENTS)
    if (rule.GetRuleParameter().Value != comments.Value or
            not isinstance(rule.GetEvaluator(), db.FilterStringEquals)):
        return None
    return dict(kind='string_equals', parameter='ALL_MODEL_INSTANCE_COMMENTS',
                value=rule.RuleString, case_sensitive=False)


def filter_row(db, doc, item, data):
    cats = categories(db.Category.GetCategory(doc, i) for i in item.GetCategories())
    try:
        value = simple_rule(db, item.GetElementFilter())
        status = 'supported' if value else 'unsupported'
    except Exception:
        problem(data, 'filter', item.Name, 'RULE_ERROR', 'Cannot read filter rule')
        status, value = 'error', None
    return dict(name=item.Name, key=item.Name, categories=cats,
                rule_status=status, rule=value)


def extract_views(db, doc, data):
    for kind, cls in [('template', db.View), ('filter', db.ParameterFilterElement)]:
        collection = kind + 's'
        data['collection_status'][collection] = 'complete'
        try:
            for item in db.FilteredElementCollector(doc).OfClass(cls):
                if kind == 'template':
                    if not item.IsTemplate:
                        continue
                    view_type = item.ViewType.ToString()
                    if view_type not in ('FloorPlan', 'ThreeD'):
                        continue
                    key = item.Name + '|' + view_type
                else:
                    key = item.Name
                try:
                    if kind == 'template':
                        row = template(db, item, view_type)
                    else:
                        row = filter_row(db, doc, item, data)
                    component(kind, row, True)
                    data[collection].append(row)
                except Exception:
                    problem(data, kind, key, 'PROPERTY_ERROR',
                            'Required properties unreadable or uncontrolled')
        except Exception:
            problem(data, kind, None, 'COLLECTION_ERROR', 'Collection unavailable')
