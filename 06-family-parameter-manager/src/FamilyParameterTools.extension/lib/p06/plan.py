from __future__ import unicode_literals
from .inputs import GUID, NAME, digest, safe


class Stop(Exception):
    """Uncertain lifecycle. Do not process another family."""


class Protected(Exception):
    pass


def conflict(meta):
    for key, expected in [('name', NAME), ('shared', True), ('guid', GUID),
                          ('binding', 'type'), ('text', True), ('identity', True),
                          ('formula', False), ('writable', True)]:
        if meta.get(key) != expected:
            return key.upper()
    return ''


def decide(snapshot, wanted, overwrite):
    metadata, old = snapshot
    missing = not metadata
    issue = ('AMBIGUOUS' if len(metadata) > 1 else
             conflict(metadata[0]) if metadata else '')
    if not old:
        issue = issue or 'NO_TYPES'
    if missing and set(old).difference(wanted):
        issue = issue or 'INCOMPLETE_COVERAGE'
    if set(wanted).difference(old):
        issue = issue or 'UNKNOWN_TYPE'
    actions = []
    if issue or missing:
        actions.append(dict(operation='CONFLICT' if issue else 'ADD',
                            reason=issue or 'MISSING', type_name='', old_status='N/A'))
    for key in sorted(wanted):
        before, value = old.get(key), wanted[key]
        status = ('unknown' if key not in old or (metadata and issue and issue != 'UNKNOWN_TYPE')
                  else 'missing' if missing else 'unset' if before is None
                  else 'empty' if before == '' else 'present')
        if issue:
            op, reason = 'SKIP', 'FAMILY_BLOCKED'
        elif before == value:
            op, reason = 'NO_CHANGE', 'EQUAL'
        elif not (before or '').strip():
            op, reason = 'SET', 'EMPTY'
        elif overwrite:
            op, reason = 'SET', 'OVERWRITE'
        else:
            op, reason = 'SKIP', 'PRESERVE_EXISTING'
        actions.append(dict(operation=op, reason=reason, type_name=key,
                            old_status=status, old_value=before, new_value=value))
    return actions


def preview(job, api):
    result = []
    overwrite = job['config']['modification_policy']['overwrite_existing']
    for rel in sorted(job['targets'], key=lambda p: p.lower()):
        wanted = job['targets'][rel]
        item = dict(relative_path=rel, source_hash='', actions=[], status='READY',
                    reason='', snapshot=None, preflight='NOT_OPENED')
        result.append(item)
        try:
            path = safe(job['root'], rel)
            item['source_hash'] = digest(path)
            with api.open(path) as doc:
                item['preflight'] = 'OPENED'
                item['snapshot'] = api.inspect(doc)
            item['preflight'] = 'INSPECTED'
            actions = decide(item['snapshot'], wanted, overwrite)
            item['actions'] = actions
            ops = set(a['operation'] for a in actions)
            if 'CONFLICT' in ops:
                item['status'] = 'CONFLICT'
            elif not ops.intersection(['ADD', 'SET']):
                item['status'] = 'SKIPPED' if 'SKIP' in ops else 'NO_CHANGE'
        except Stop:
            raise
        except Protected:
            item.update(status='SKIPPED', reason='ALREADY_OPEN')
        except Exception as exc:
            error = 'UNKNOWN_FILE' if not item['source_hash'] else 'PREFLIGHT_' + type(exc).__name__
            item.update(status='ERROR', reason=error)
        if not item['actions']:
            item['actions'] = [dict(operation='SKIP', reason=item['reason'],
                type_name=k, new_value=wanted[k], old_status='unknown') for k in sorted(wanted)]
    return result
