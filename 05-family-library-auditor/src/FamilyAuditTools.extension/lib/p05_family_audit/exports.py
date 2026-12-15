# -*- coding: utf-8 -*-
"""Frozen CSV v1 headers; unique output directory prevents overwrites."""
import io
import json
import os
try:
    text = unicode
except NameError:
    text = str

HEADERS = {
 'families': 'audit_run_id,library_id,file_id,content_hash,relative_path,internal_family_name,category_key,type_count,scan_status,error_code',
 'family_types': 'audit_run_id,file_id,type_key,type_name',
 'family_parameters': 'audit_run_id,file_id,parameter_key,name,shared_guid,binding,data_type,storage_type',
 'family_values': 'audit_run_id,file_id,type_key,parameter_key,value,unit,value_status',
 'findings': 'audit_run_id,file_id,target_key,rule_id,result,severity,expected,actual,message'}


def cell(value):
    if value is None:
        return ''
    if isinstance(value, (dict, list, bool)):
        value = json.dumps(value, ensure_ascii=False, sort_keys=True)
    value = text(value)
    return '"' + value.replace('"', '""') + '"'


def export_run(run, parent):
    destination = os.path.join(parent, run['audit_run_id'])
    os.makedirs(destination)  # Never overwrite a previous run.
    tables = dict((name, []) for name in HEADERS)
    for family in run['families']:
        base = {'audit_run_id': run['audit_run_id'], 'library_id': run['library_id'], 'file_id': family['file_id']}
        row = dict(base)
        row.update(family)
        tables['families'].append(row)
        inventory = family.get('inventory', {})
        for table, key in [('family_types', 'types'), ('family_parameters', 'parameters'), ('family_values', 'values'), ('findings', 'findings')]:
            records = family.get(key, []) if table == 'findings' else inventory.get(key, [])
            for record in records:
                row = dict(base)
                row.update(record)
                tables[table].append(row)
    filenames = []
    for name in sorted(HEADERS):
        headers = HEADERS[name].split(',')
        filename = name + '.csv'
        with io.open(os.path.join(destination, filename), 'w', encoding='utf-8', newline='') as stream:
            stream.write(text(HEADERS[name]) + '\r\n')
            for row in tables[name]:
                stream.write(','.join(cell(row.get(key)) for key in headers) + '\r\n')
        filenames.append(filename)
    # Full JSON preserves metadata and value states omitted from normalized CSVs.
    with io.open(os.path.join(destination, 'audit.json'), 'w', encoding='utf-8') as stream:
        stream.write(text(json.dumps(run, ensure_ascii=False, sort_keys=True, indent=2)))
    manifest = dict((key, run[key]) for key in ('schema_version', 'standard_id', 'standard_version', 'audit_run_id', 'library_id', 'started_utc', 'ended_utc', 'counts'))
    manifest['exported_filenames'] = filenames + ['audit.json', 'manifest.json']
    manifest['row_counts'] = dict((key, len(value)) for key, value in tables.items())
    with io.open(os.path.join(destination, 'manifest.json'), 'w', encoding='utf-8') as stream:
        stream.write(text(json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2)))
    return destination
