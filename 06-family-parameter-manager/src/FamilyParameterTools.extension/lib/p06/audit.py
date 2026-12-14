"""Compare selected P05 v1 findings using explicit P06 revision lineage."""
from __future__ import unicode_literals
import hashlib
import re
from .inputs import rows, require

FAMILIES = 'audit_run_id,library_id,file_id,content_hash,relative_path,internal_family_name,category_key,type_count,scan_status,error_code'
FINDINGS = 'audit_run_id,file_id,target_key,rule_id,result,severity,expected,actual,message'


def read(path, header):
    stream = rows(path)
    keys = header.split(',')
    require(next(stream, None) == keys, 'Unexpected audit header')
    for row in stream:
        require(len(row) == len(keys), 'Audit row width')
        yield dict(zip(keys, row))


def index(manifest, families, findings):
    require(manifest['schema_version'] == '1.0.0', 'Unsupported audit schema')
    run = manifest['audit_run_id']
    library = manifest['library_id']
    require(all([run, library, manifest['standard_id'], manifest['standard_version']]),
            'Missing audit identity')
    files, ids = {}, {}
    for f in families:
        rel = f['relative_path'].lower()
        key = hashlib.sha256((library+'\n'+rel).encode('utf8')).hexdigest()
        require(f['audit_run_id'] == run and f['library_id'] == library and
                key == f['file_id'] and rel not in files, 'Ambiguous audit identity')
        ids[key] = rel
        files[rel] = (f, {})
    for row in findings:
        require(row['audit_run_id'] == run and row['file_id'] in ids, 'Orphan finding')
        targets = files[ids[row['file_id']]][1]
        key = row['rule_id'], row['target_key']
        require(key not in targets and all(key) and
                (key[1] == 'file' or (key[1].startswith('type:') and key[1][5:])),
                'Invalid or duplicate target')
        targets[key] = row
    return manifest, files


def comparable(files, path, revision):
    family, findings = files.get(path.lower(), ({}, {}))
    if (re.match('^[a-f0-9]{64}$', revision) and
            family.get('content_hash') == revision and family.get('scan_status') == 'COMPLETED'):
        return findings
    return {}


def compare(before, after, changes, rule_ids):
    first, sources = before
    last, outputs = after
    require(first['audit_run_id'] != last['audit_run_id'] and
            all(first[k] == last[k] for k in ('standard_id','standard_version')),
            'Incomparable runs')
    result = []
    seen = set()
    for change in changes:
        src = change['relative_path']
        dst = change['output_relative_path']
        require(src.lower() not in seen, 'Duplicate source')
        seen.add(src.lower())
        old = comparable(sources, src, change['source_hash'])
        new = {}
        if change['status'] == 'COMMITTED_SAVED_VERIFIED' and dst:
            new = comparable(outputs, dst, change['output_hash'])
        keys = sorted(k for k in set(old).union(new) if k[0] in rule_ids)
        for key in keys or [('', '')]:
            a, b = old.get(key, {}), new.get(key, {})
            start, end = a.get('result'), b.get('result')
            state = 'UNASSESSED'
            if change['status'] == 'CONFLICT':
                state = 'OPEN_CONFLICT'
            elif start in ('PASS','FAIL') and end in ('PASS','FAIL') and a['expected'] == b['expected']:
                state = {('FAIL','PASS'):'FIXED', ('FAIL','FAIL'):'OPEN',
                         ('PASS','FAIL'):'REGRESSION', ('PASS','PASS'):'UNCHANGED'}[start,end]
            elif start == 'FAIL':
                state = 'UNRESOLVED'
            result.append(dict(change, before_run=first['audit_run_id'],
                after_run=last['audit_run_id'], before_file=a.get('file_id'),
                after_file=b.get('file_id'), rule_id=key[0], target_key=key[1],
                before=start, after=end, outcome=state))
    return result
