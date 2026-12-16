"""Temporary read-only diagnostic: export the filter trees of the active project."""
from __future__ import unicode_literals
import io
import json
import os
import sys
import uuid

from pyrevit import DB, forms, revit

# button -> panel -> tab -> extension -> src -> project
PROJECT = os.path.abspath(os.path.join(os.path.dirname(__file__), *[os.pardir] * 5))


def rule_info(rule):
    info = dict(type=rule.GetType().FullName)
    if isinstance(rule, DB.FilterInverseRule):
        info['inner_rule'] = rule_info(rule.GetInnerRule())
        return info
    parameter = int(rule.GetRuleParameter().Value)
    comments = DB.ElementId(DB.BuiltInParameter.ALL_MODEL_INSTANCE_COMMENTS)
    info['parameter_id'] = parameter
    info['is_instance_comments'] = parameter == int(comments.Value)
    if isinstance(rule, DB.FilterStringRule):
        info['evaluator'] = rule.GetEvaluator().GetType().FullName
        info['value'] = rule.RuleString
    return info


def tree(node):
    if node is None:
        return None
    info = dict(type=node.GetType().FullName, inverted=bool(node.Inverted))
    if isinstance(node, DB.ElementLogicalFilter):
        info['children'] = [tree(child) for child in node.GetFilters()]
    elif isinstance(node, DB.ElementParameterFilter):
        info['rules'] = [rule_info(rule) for rule in node.GetRules()]
    return info


def main():
    doc = revit.doc
    if doc is None or doc.IsFamilyDocument:
        raise ValueError('Open a project document')
    before = doc.IsModified
    filters = []
    for item in DB.FilteredElementCollector(doc).OfClass(DB.ParameterFilterElement):
        row = dict(name=item.Name)
        try:
            row['tree'] = tree(item.GetElementFilter())
        except Exception as exc:
            row['error'] = '{0}'.format(exc)
        filters.append(row)
    filters.sort(key=lambda row: row['name'])
    path = doc.PathName
    inside = path.lower().startswith(PROJECT.lower() + os.sep)
    data = dict(
        document_title=doc.Title,
        # Never export private absolute paths.
        document_path=(path[len(PROJECT) + 1:].replace('\\', '/')
                       if inside else 'OUTSIDE_PROJECT'),
        modified_before=bool(before), modified_after=bool(doc.IsModified),
        revit_version=doc.Application.SubVersionNumber,
        revit_build=doc.Application.VersionBuild,
        python_version=sys.version, filters=filters)
    folder = os.path.join(PROJECT, 'outputs')
    if not os.path.isdir(folder):
        raise ValueError('Project outputs folder not found')
    output = os.path.join(folder, 'p08-filter-diagnostic-{0}.json'.format(uuid.uuid4()))
    with io.open(output, 'w', encoding='utf-8') as stream:
        stream.write('{0}'.format(json.dumps(data, indent=2, sort_keys=True)))
    forms.alert('Filters exported: {0}\n{1}'.format(len(filters), output),
                title='P08 Filter Diagnostic')


try:
    main()
except Exception as exc:
    forms.alert('Diagnostic failed.\n{0}'.format(exc), title='P08 Filter Diagnostic')
