from __future__ import unicode_literals
from contextlib import contextmanager
from .plan import Stop


@contextmanager
def selected(app, path):
    previous = app.SharedParametersFilename
    try:
        app.SharedParametersFilename = path
        yield
    finally:
        try:
            app.SharedParametersFilename = previous
            if app.SharedParametersFilename != previous:
                raise Stop('Selection mismatch')
        except Exception:
            raise Stop('Restore shared parameter selection manually')


def transact(tx, action, log):
    try:
        log['transaction'] = str(tx.Start())
        if log['transaction'] != 'Started':
            raise ValueError('Start failed')
        action()
        log['transaction'] = str(tx.Commit())
        if log['transaction'] != 'Committed':
            raise ValueError('Commit failed')
    except Exception:
        try:
            status = str(tx.GetStatus())
            if status == 'Started':
                status = str(tx.RollBack())
            log['transaction'] = status
        except Exception:
            log['transaction'] = 'UNCERTAIN'
            raise Stop('Review transaction and rollback manually')
        if status not in ('RolledBack', 'Uninitialized', 'Committed'):
            raise Stop('Indeterminate transaction')
        raise


def modify(api, doc, definition, actions, log):
    def apply():
        if actions[0]['operation'] == 'ADD':
            with selected(api.app, definition):
                api.add(doc)
        assignments = {a["type_name"]: a["new_value"] for a in actions
                       if a["operation"] == "SET"}
        if assignments:
            api.assign(doc, assignments)
    transact(api.transaction(doc), apply, log)


def execute(api, job, item, folder, log):
    import os
    from .inputs import digest, safe, require
    from .plan import Protected, conflict
    rel = item['relative_path']
    phase = 'ERROR'
    log.update(status=item['status'], reason=item['reason'], transaction='NOT_STARTED',
               save='NOT_SAVED', verification='NOT_RUN', output_relative_path='',
               output_hash='')
    if item['status'] != 'READY':
        return
    log['status'] = 'ERROR'
    try:
        source = safe(job['root'], rel)
        if digest(source) != item['source_hash']:
            raise Stop('Source changed')
        destination = safe(folder, rel)
        expected = item['snapshot'][1].copy()
        expected.update((a['type_name'], a['new_value']) for a in item['actions']
                        if a['operation'] == 'SET')
        with api.open(source) as doc:
            if api.inspect(doc) != item['snapshot'] or digest(source) != item['source_hash']:
                raise Stop('Preview invalidated')
            modify(api, doc, job['definition'], item['actions'], log)
            phase = 'SAVE_FAILED'
            log['save'] = 'FAILED'
            require(not os.path.lexists(destination), 'Occupied output')
            parent = os.path.dirname(destination)
            if not os.path.isdir(parent):
                os.makedirs(parent)
            api.save(doc, destination)
            log.update(save='SAVED', output_relative_path=rel)
        phase = 'VERIFY_FAILED'
        log['verification'] = 'FAILED'
        log['output_hash'] = digest(destination)
        with api.open(destination) as saved:
            params, actual = api.inspect(saved)
            require(len(params) == 1 and not conflict(params[0]), 'Metadata mismatch')
            require(actual == expected, 'Values mismatch')
        require(digest(destination) == log['output_hash'], 'Output changed')
        if digest(source) != item['source_hash']:
            raise Stop('Source changed')
        log.update(status='COMMITTED_SAVED_VERIFIED', verification='VERIFIED')
    except Stop:
        raise
    except Protected:
        if phase == 'VERIFY_FAILED':
            log.update(status=phase, reason='OUTPUT_ALREADY_OPEN')
        else:
            log.update(status='SKIPPED', reason='ALREADY_OPEN')
    except Exception as exc:
        if log['transaction'] == 'RolledBack':
            phase = 'ROLLED_BACK'
        reason = str(exc) if isinstance(exc, ValueError) else type(exc).__name__
        log.update(status=phase, reason=reason)
