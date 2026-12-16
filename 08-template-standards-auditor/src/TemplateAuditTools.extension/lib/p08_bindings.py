"""Resolve bound shared definitions within one document only."""
from __future__ import unicode_literals

from p08_contract import component, require
from p08_views import categories, problem


def binding_row(db, definition, binding, guid):
    if isinstance(binding, db.InstanceBinding):
        mode = 'instance'
    elif isinstance(binding, db.TypeBinding):
        mode = 'type'
    else:
        raise ValueError('Unknown binding')
    spec = definition.GetDataType()
    require(spec.TypeId, 'Unknown specification')
    token = 'text' if spec.Equals(db.SpecTypeId.String.Text) else 'revit:' + spec.TypeId
    return dict(key=guid, guid=guid, name=definition.Name, binding=mode,
                categories=categories(binding.Categories), data_type=token)


def extract_bindings(db, doc, data):
    data['collection_status']['project_parameters'] = 'complete'
    try:
        iterator = doc.ParameterBindings.ForwardIterator()
        iterator.Reset()
        while iterator.MoveNext():
            definition = iterator.Key
            element = doc.GetElement(definition.Id)
            require(isinstance(element, db.ParameterElement), 'Unresolved parameter')
            if not isinstance(element, db.SharedParameterElement):
                continue
            guid = element.GuidValue.ToString('D').lower()
            try:
                row = binding_row(db, definition, iterator.Current, guid)
                component('project_parameter', row, True)
                data['project_parameters'].append(row)
            except Exception:
                problem(data, 'project_parameter', guid, 'BINDING_ERROR',
                        'Cannot resolve shared binding, type or categories')
    except Exception:
        problem(data, 'project_parameter', None, 'COLLECTION_ERROR',
                'Cannot enumerate bound definitions or establish shared identity')
