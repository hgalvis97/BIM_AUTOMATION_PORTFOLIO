# -*- coding: utf-8 -*-
"""Read-only Revit boundary. No API object escapes this module."""
import math
try:
    text = unicode
except NameError:
    text = str


def read_inventory(document, db):
    manager = document.FamilyManager
    types = sorted(list(manager.Types), key=lambda item: text(item.Name))
    parameters = list(manager.Parameters)
    definitions, values, issues = [], [], []
    for parameter in parameters:
        local = 'local:' + text(parameter.Id.Value)
        record = {'parameter_key': local, 'name': None, 'shared_guid': None,
                  'is_shared': None, 'binding': None, 'data_type': None,
                  'storage_type': None, 'family_ui_group': None,
                  'formula': None, 'metadata_status': 'complete'}
        try:
            definition = parameter.Definition
            record.update(name=text(definition.Name), is_shared=bool(parameter.IsShared),
                          binding='instance' if parameter.IsInstance else 'type',
                          storage_type=text(parameter.StorageType.ToString()),
                          is_read_only=bool(parameter.IsReadOnly), formula=parameter.Formula)
            if parameter.IsShared:
                record['shared_guid'] = text(parameter.GUID).lower()
                record['parameter_key'] = 'shared:' + record['shared_guid']
            data_type = definition.GetDataType()
            record['data_type_id'] = text(data_type.TypeId)
            record['data_type'] = 'Text' if data_type.Equals(db.SpecTypeId.String.Text) else text(data_type.TypeId)
            group = definition.GetGroupTypeId()
            record['group_type_id'] = text(group.TypeId)
            record['family_ui_group'] = 'Identity Data' if group.Equals(db.GroupTypeId.IdentityData) else text(group.TypeId)
        except Exception:
            record['metadata_status'] = 'error'
            issues.append({'parameter_key': record['parameter_key'], 'code': 'PARAMETER_METADATA_ERROR'})
        definitions.append(record)
        for family_type in types:
            row = {'type_key': 'type:' + text(family_type.Name),
                   'parameter_key': record['parameter_key'], 'value': None,
                   'unit': '', 'value_status': 'unsupported'}
            try:
                if record['binding'] != 'type':
                    pass  # Instance defaults are deliberately not observed values.
                elif not family_type.HasValue(parameter):
                    row['value_status'] = 'unset'
                else:
                    storage = record['storage_type']
                    if storage == 'String':
                        value = family_type.AsString(parameter)
                        row.update(value=text(value) if value is not None else None,
                                   value_status='present' if value is not None else 'unset')
                    elif storage == 'Integer':
                        row.update(value=text(family_type.AsInteger(parameter)), value_status='present')
                    elif storage == 'ElementId':
                        row.update(value=text(family_type.AsElementId(parameter).Value), value_status='present')
                    elif storage == 'Double':
                        value = family_type.AsDouble(parameter)
                        if parameter.Definition.GetDataType().Equals(db.SpecTypeId.Length):
                            value = db.UnitUtils.ConvertFromInternalUnits(value, db.UnitTypeId.Millimeters)
                            row['unit'] = 'mm'
                        else:
                            row['unit'] = 'revit_internal:' + record.get('data_type_id', '')
                        if math.isnan(value) or math.isinf(value):
                            raise ValueError('Nonfinite value')
                        row.update(value=format(value, '.17g'), value_status='present')
            except Exception:
                row['value_status'] = 'error'
            values.append(row)
    keys = [p['parameter_key'] for p in definitions]
    if len(keys) != len(set(keys)):
        raise ValueError('Duplicate parameter identity; inventory cannot be exported safely')
    return {'types': [{'type_key': 'type:' + text(t.Name), 'type_name': text(t.Name)} for t in types],
            'parameters': sorted(definitions, key=lambda p: p['parameter_key']),
            'values': sorted(values, key=lambda v: (v['type_key'], v['parameter_key'])),
            'issues': issues, 'parameter_list_complete': True}
