"""Runtime checks for the frozen v1 standard and normalized inventory."""
from __future__ import unicode_literals
import json
import re

try:
    strings = (basestring,)
    integers = (int, long)
except NameError:
    strings = (str,)
    integers = (int,)

KINDS = ('template', 'filter', 'project_parameter')
COLLECTIONS = tuple(k + 's' for k in KINDS)
STATES = ('complete', 'partial', 'error')
GUID = r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}'


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def unique(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, 'Duplicate JSON member: ' + key)
        obj[key] = value
    return obj


def fields(obj, names):
    require(isinstance(obj, dict) and set(obj) == set(names.split()),
            'Expected exactly: ' + names)


def label(value, field):
    require(isinstance(value, strings) and value.strip(), 'Invalid ' + field)
    value.encode('utf-8')


def pattern(value, regex, field):
    label(value, field)
    require(re.match(regex + r'\Z', value), 'Invalid ' + field)


def rule(obj):
    fields(obj, 'kind parameter value case_sensitive')
    require(obj['kind'] == 'string_equals' and
            obj['parameter'] == 'ALL_MODEL_INSTANCE_COMMENTS' and
            isinstance(obj['value'], strings) and obj['case_sensitive'] is False,
            'Unsupported rule definition')
    obj['value'].encode('utf-8')


def component(kind, row, observed):
    if kind == 'template':
        fields(row, 'key name view_type properties')
        view = row['view_type']
        require(view in ('FloorPlan', 'ThreeD'), 'Invalid view type')
        props = row['properties']
        if view == 'FloorPlan':
            fields(props, 'scale detail_level')
            require(type(props['scale']) in integers and props['scale'] > 0,
                    'Invalid scale')
        else:
            fields(props, 'detail_level')
        require(props['detail_level'] in ('Coarse', 'Medium', 'Fine'), 'Invalid detail')
    elif kind == 'filter':
        fields(row, 'key name categories rule' + (' rule_status' if observed else ''))
        status = row.get('rule_status', 'supported')
        if status == 'supported':
            rule(row['rule'])
        else:
            require(status in ('error', 'unsupported') and row['rule'] is None,
                    'Invalid rule status/value')
    else:
        fields(row, 'key guid name binding categories data_type')
        pattern(row['guid'], GUID, 'GUID')
        require(row['binding'] in ('instance', 'type'), 'Invalid binding')
        label(row['data_type'], 'data type')
        require(observed or row['data_type'] == 'text', 'Expected text')
    label(row['name'], 'name')
    require('|' not in row['name'], 'Reserved separator')
    key = row.get('guid', row['name'])
    if kind == 'template':
        key += '|' + view
    require(key == row['key'], 'Inconsistent component key')
    if 'categories' in row:
        cats = row['categories']
        require(isinstance(cats, list) and cats, 'Expected categories')
        for cat in cats:
            pattern(cat, 'OST_[A-Za-z0-9_]+', 'category')
        require(cats == sorted(set(cats)), 'Expected sorted unique categories')


def completeness(doc):
    states = doc['collection_status']
    fields(states, ' '.join(COLLECTIONS))
    require(all(s in STATES for s in states.values()), 'Invalid collection status')
    require(isinstance(doc['errors'], list), 'Expected errors array')
    affected = set()
    for err in doc['errors']:
        fields(err, 'component_kind component_key code message')
        kind, key = err['component_kind'], err['component_key']
        require(kind in KINDS + ('document',), 'Invalid error kind')
        for field in ('code', 'message'):
            label(err[field], field)
        if key is not None:
            label(key, 'error key')
            if kind == 'project_parameter':
                pattern(key, GUID, 'error GUID')
            elif kind == 'template':
                pattern(key, r'[^|]+[|](FloorPlan|ThreeD)', 'template error key')
            elif kind == 'filter':
                require('|' not in key, 'Invalid filter error key')
            else:
                require(key == doc['document_key'], 'Wrong document error key')
        if kind != 'document':
            require(states[kind + 's'] != 'complete', 'Error in complete collection')
        affected.add((kind, key))
    status = doc['extraction_status']
    complete = all(s == 'complete' for s in states.values())
    fatal = any(k == 'document' for k, key in affected)
    require(status in STATES and (status == 'complete') == (complete and not affected)
            and (not fatal or status == 'error'), 'Inconsistent extraction status')
    for item in doc['filters']:
        if item['rule_status'] == 'error':
            require(('filter', item['key']) in affected, 'Missing rule diagnostic')


def document_label(key):
    label(key, 'document key')
    require('/' not in key and '\\' not in key and not key.isdigit(),
            'Expected document label')


def validate(doc, observed=False):
    names = ('document_key extraction_status collection_status errors' if observed
             else 'standard_id standard_version')
    fields(doc, 'schema_version provenance templates filters project_parameters ' + names)
    require(doc['schema_version'] == '1.0', 'Unsupported schema version')
    source = 'REVIT_EXTRACTED' if observed else 'REVIT_VERIFIED'
    require(doc['provenance'] in (('SYNTHETIC', source) if observed else ('SYNTHETIC', 'MANUAL_REPORTED', source)), 'Invalid provenance')
    if observed:
        key = doc['document_key']
        document_label(key)
    else:
        label(doc['standard_id'], 'standard ID')
        pattern(doc['standard_version'], r'[0-9]+[.][0-9]+[.][0-9]+', 'version')
    for kind in KINDS:
        rows = doc[kind + 's']
        require(isinstance(rows, list), 'Expected array: ' + kind)
        seen = set()
        for row in rows:
            component(kind, row, observed)
            require(row['key'] not in seen, 'Duplicate key: ' + row['key'])
            seen.add(row['key'])
    if observed:
        completeness(doc)
    return doc


def parse(raw, observed=False):
    require(not raw.startswith(b'\xef\xbb\xbf'), 'Unexpected UTF-8 BOM')
    return validate(json.loads(raw.decode('utf-8'), object_pairs_hook=unique), observed)


def read(path):
    with open(path, 'rb') as stream:
        return stream.read()
