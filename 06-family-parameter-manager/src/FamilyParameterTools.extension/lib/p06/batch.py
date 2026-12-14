from __future__ import unicode_literals
import csv
import os
import time
import uuid
from collections import Counter
from .inputs import PY2, digest, safe, text, GUID, require
from .plan import Stop
from .writer import execute

PLAN = 'run_id relative_path source_hash parameter_key overwrite_existing type_name operation old_status old_value new_value reason'
CHANGES = 'run_id relative_path source_hash preflight status reason transaction save verification output_relative_path output_hash final_source_hash elapsed_ms'


def table(path, fields, records):
    keys = fields.split()
    handle = open(path, 'wb') if PY2 else open(path, 'w', encoding='utf8', newline='')
    with handle:
        writer = csv.writer(handle)
        writer.writerow([k.encode('utf8') for k in keys] if PY2 else keys)
        for record in records:
            values = [record.get(k) for k in keys]
            if PY2:
                values = [text(v).encode('utf8') if v is not None else b'' for v in values]
            writer.writerow(values)


def unchanged(job, item):
    try:
        return digest(safe(job['root'], item['relative_path']))
    except (OSError, IOError, ValueError):
        return ''


def batch(api, job, plan, reload_inputs, confirmed, cancelled):
    dry = job['config']['execution']['dry_run']
    if dry:
        return None
    run = text(uuid.uuid4())
    folder = safe(job['output'], run)
    copies = safe(folder, 'copies')
    require(not os.path.exists(folder), 'Run already exists')
    os.makedirs(folder)
    actions = [dict(action, run_id=run, relative_path=item['relative_path'],
                    source_hash=item['source_hash'], parameter_key='shared:'+GUID,
                    overwrite_existing=job['config']['modification_policy']['overwrite_existing'])
               for item in plan for action in item['actions']]
    table(os.path.join(folder,'change_plan.csv'), PLAN, actions)
    results = []
    stop = '' if confirmed else 'DECLINED'
    if not stop and any(unchanged(job, i) != i['source_hash'] for i in plan):
        stop = 'SOURCE_CHANGED'
    for index, item in enumerate(plan):
        start = time.time()
        row = dict(run_id=run, relative_path=item['relative_path'], preflight=item['preflight'],
                   source_hash=item['source_hash'], transaction='NOT_STARTED',
                   save='NOT_SAVED', verification='NOT_RUN')
        try:
            if not stop and cancelled(index):
                stop = 'CANCELLED'
            if stop:
                row.update(status='CANCELLED', reason=stop)
            else:
                if reload_inputs() != job:
                    raise Stop('Input changed')
                execute(api, job, item, copies, row)
        except Exception as error:
            stop = 'SAFETY_STOP'
            reason = text(error) if isinstance(error, Stop) else type(error).__name__
            row.update(status='ERROR', reason=stop+' '+reason)
        row['elapsed_ms'] = int(1000*(time.time()-start))
        results.append(row)
        table(os.path.join(folder, 'changes.csv'), CHANGES, results)
    for item, row in zip(plan, results):
        current = unchanged(job, item)
        row['final_source_hash'] = current
        if current != item['source_hash']:
            row.update(status='ERROR', reason='SOURCE_CHANGED')
    table(os.path.join(folder,'changes.csv'), CHANGES, results)
    return folder, results, dict(Counter(r['status'] for r in results))
