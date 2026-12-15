# -*- coding: utf-8 -*-
"""Sequential orchestration and plain-data reporting contract."""
import datetime
import hashlib
import time
import uuid
from p05_family_audit.family_reader import inspect_family
from p05_family_audit.standards import evaluate, compliance


def utc_now():
    return datetime.datetime.utcnow().isoformat() + 'Z'


def audit(files, library_id, config, access, reader, cancelled=lambda: False):
    if not library_id or not library_id.strip():
        raise ValueError('A stable logical library ID is required')
    run = {'audit_run_id': str(uuid.uuid4()), 'library_id': library_id,
           'schema_version': '1.0.0', 'standard_id': config['standard_id'],
           'standard_version': config['standard_version'], 'started_utc': utc_now(), 'families': []}
    stop = False
    for source in files:
        start = time.time()
        relative = source['relative_path']
        if '/' in relative or '\\' in relative or relative in ('.', '..'):
            raise ValueError('MVP requires library-relative basenames')
        identity = hashlib.sha256((library_id + '\n' + relative.lower()).encode('utf-8')).hexdigest()
        stop = stop or cancelled()
        result = {'scan_status': 'CANCELLED', 'error_code': 'BATCH_STOPPED'} if stop else inspect_family(source['path'], access, reader)
        result.update(file_id=identity, relative_path=relative, duration_seconds=time.time() - start)
        result['content_hash'] = result.get('hash_before', '')
        result['findings'] = []
        if result['scan_status'] == 'COMPLETED':
            result['findings'] = evaluate(result['inventory'], config)
        elif result['scan_status'] == 'ERROR':
            result['findings'] = [{'target_key': 'file', 'rule_id': result['error_code'], 'result': 'ERROR',
                                   'severity': 'ERROR', 'expected': 'readable compatible family',
                                   'actual': result.get('phase', ''), 'message': result['error_code']}]
        result['compliance_status'] = compliance(result['findings'])
        result['type_count'] = len(result['inventory']['types']) if 'inventory' in result else None
        run['families'].append(result)
        stop = stop or result.get('stop_required', False)
    run['ended_utc'] = utc_now()
    run['counts'] = {}
    for family in run['families']:
        status = family['scan_status']
        run['counts'][status] = run['counts'].get(status, 0) + 1
    return run
