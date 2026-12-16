"""One new output directory per audit. summary.json is written last."""
from __future__ import unicode_literals
import hashlib
import json
import os

from p08_contract import KINDS, parse, read, document_label
from p08_compare import compare, failure, summary

FINDINGS = ('audit_run_id document_key component_kind component_key rule_id '
            'expected actual result severity message')
COMMON = ('audit_run_id document_key component_key provenance extraction_status '
          'collection_status errors ')
DETAIL = {'template': ('template', 'name view_type properties'),
          'filter': ('filter', 'name categories rule_status rule'),
          'project_parameter': ('binding', 'guid name binding categories data_type')}


def token(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, allow_nan=False,
                      separators=(',', ':'))


def write_csv(path, header, rows):
    columns = header.split()
    with open(path, 'wb') as stream:
        stream.write(b'\xef\xbb\xbf')
        stream.write((','.join(columns) + '\r\n').encode('utf-8'))
        for row in rows:
            # Quote every token, including JSON's own string delimiters.
            cells = ['"' + token(row[c]).replace('"', '""') + '"' for c in columns]
            stream.write((','.join(cells) + '\r\n').encode('utf-8'))


def inventory(doc, kind, run):
    for row in sorted(doc[kind + 's'], key=lambda item: item['key']):
        errors = [e for e in doc['errors'] if e['component_kind'] == 'document' or
                  (e['component_kind'] == kind and e['component_key'] in (None, row['key']))]
        yield dict(row, audit_run_id=run, document_key=doc['document_key'],
                   component_key=row['key'], provenance=doc['provenance'],
                   extraction_status=doc['extraction_status'], errors=errors,
                   collection_status=doc['collection_status'][kind + 's'])


def audit(standard_path, source, output, run, live=False, label=None):
    """Source is a JSON path, or a deferred reader for the active document."""
    metadata = dict(audit_run_id=run, schema_version='1.0')
    doc = None
    document = 'invalid-input'
    try:
        if live:
            document_label(label)
            document = label
        else:
            raw = read(source)
            doc = parse(raw, True)
            document = doc['document_key']
        config = read(standard_path)
        standard = parse(config)
        metadata.update(standard_id=standard['standard_id'],
                        standard_version=standard['standard_version'], standard_provenance=standard['provenance'],
                        standard_sha256=hashlib.sha256(config).hexdigest())
        if live and standard['provenance'] not in ('REVIT_VERIFIED', 'MANUAL_REPORTED'):
            raise ValueError('Select a real reviewed standard; synthetic standards cannot audit Revit')
        if live:
            raw = token(source()).encode('utf-8')
            doc = parse(raw, True)
            if doc['document_key'] != document:
                raise ValueError('Unexpected document label')
        metadata['inventory_sha256'] = hashlib.sha256(raw).hexdigest()
        metadata.update(provenance=doc['provenance'], extraction_status=doc['extraction_status'])
        if (standard['provenance'] == 'SYNTHETIC') != (doc['provenance'] == 'SYNTHETIC'):
            raise ValueError('Standard and inventory provenance conflict')
        rows = compare(standard, doc, run)
    except (ValueError, IOError, OSError, RuntimeError) as exc:
        reason = exc.args[0] if type(exc) is ValueError else 'Unreadable input'
        doc = None
        rows = failure(run, document, 'input', reason)
    os.makedirs(output)
    write_csv(os.path.join(output, 'template_findings.csv'), FINDINGS, rows)
    if doc:
        with open(os.path.join(output, 'inventory.json'), 'wb') as stream:
            stream.write(raw)
        for kind in KINDS:
            prefix, details = DETAIL[kind]
            write_csv(os.path.join(output, prefix + '_inventory.csv'),
                      COMMON + details, inventory(doc, kind, run))
    metadata.update(summary(rows), document_key=document)
    with open(os.path.join(output, 'summary.json'), 'wb') as stream:
        stream.write(token(metadata).encode('utf-8'))
    return metadata
