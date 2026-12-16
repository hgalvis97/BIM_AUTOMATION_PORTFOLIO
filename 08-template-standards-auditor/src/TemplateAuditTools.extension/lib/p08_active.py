"""Orchestrate read-only access to the user-selected active model."""
from __future__ import unicode_literals

from p08_bindings import extract_bindings
from p08_views import extract_views, snapshot


def capture(db, doc, label):
    data = snapshot(label)
    try:
        if doc is None or not doc.IsValidObject or doc.IsFamilyDocument:
            raise ValueError('Open a project document')
        before = doc.IsModified
        extract_views(db, doc, data)
        extract_bindings(db, doc, data)
        if before != doc.IsModified:
            raise ValueError('Document modification state changed')
        states = set(data['collection_status'].values())
        if states == set(['error']):
            raise ValueError('No readable collections')
        if states == set(['complete']):
            data['extraction_status'] = 'complete'
    except Exception as exc:
        data['extraction_status'] = 'error'
        reason = exc.args[0] if type(exc) is ValueError else 'Active project unavailable'
        data['errors'].append(dict(component_kind='document', component_key=None,
                                   code='DOCUMENT_ERROR', message=reason))
    for collection in data['collection_status']:
        data[collection].sort(key=lambda item: item['key'])
    data['errors'].sort(key=lambda e: (e['component_kind'], e['component_key'] or '', e['code']))
    return data
