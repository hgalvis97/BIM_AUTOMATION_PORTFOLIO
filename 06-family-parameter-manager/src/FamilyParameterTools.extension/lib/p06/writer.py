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
            if status not in ('RolledBack', 'Uninitialized', 'Committed'):
                raise Stop('Indeterminate transaction')
        except Exception:
            raise Stop('Review transaction and rollback manually')
        raise


def modify(api, doc, definition, actions, log):
    def apply():
        if actions[0]['operation'] == 'ADD':
            with selected(api.app, definition):
                api.add(doc)
    transact(api.transaction(doc), apply, log)
