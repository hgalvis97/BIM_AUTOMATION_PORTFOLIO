"""Compare validated snapshots without touching Revit objects."""
from __future__ import unicode_literals
from operator import itemgetter

from p08_contract import KINDS, validate

LEVELS = dict(PASS='INFO', EXTRA='INFO', MISSING='ERROR', MISMATCH='ERROR',
              ERROR='ERROR', NOT_EVALUATED='WARNING')
ORDER = itemgetter('document_key', 'component_kind', 'component_key', 'rule_id')


def finding(run, document, kind, key, field, expected, actual, result, message=''):
    return dict(audit_run_id=run, document_key=document, component_kind=kind,
                component_key=key, rule_id=field, expected=expected, actual=actual,
                result=result, severity=LEVELS[result], message=message or result)


def failure(run, document, field, reason):
    return [finding(run, document, 'document', document, field, None, None,
                    'ERROR', reason)]


def properties(kind, item):
    if kind == 'template':
        return dict(('properties.' + name, value)
                    for name, value in item['properties'].items())
    fields = (('categories', 'rule') if kind == 'filter' else
              ('name', 'binding', 'categories', 'data_type'))
    return dict((name, item[name]) for name in fields)


def compare(standard, doc, run):
    try:
        validate(standard)
        validate(doc, True)
    except ValueError as exc:
        return failure(run, 'invalid-input', 'input', exc.args[0])
    document = doc['document_key']
    if doc['extraction_status'] == 'error':
        return failure(run, document, 'extraction', 'Unusable document')
    rows = []
    for kind in KINDS:
        collection = kind + 's'
        status = doc['collection_status'][collection]
        expected = dict((r['key'], r) for r in standard[collection])
        observed = dict((r['key'], r) for r in doc[collection])
        errors = {}
        for err in doc['errors']:
            if err['component_kind'] == kind:
                errors.setdefault(err['component_key'], []).append(err['message'])
        for key in set(expected) | set(observed):
            want, got = expected.get(key), observed.get(key)
            diagnostics = errors.get(None, []) + errors.get(key, [])
            # A retained rule_status=error explicitly scopes that read failure.
            rule_error = got and got.get('rule_status') == 'error'
            unreliable = (status == 'error' or None in errors or
                          (key in errors and not rule_error) or
                          (got is None and status != 'complete'))
            if unreliable and not want:
                continue
            if unreliable:
                result = 'NOT_EVALUATED'
            elif not want:
                result = 'EXTRA'
            elif not got:
                result = 'MISSING'
            else:
                result = 'PASS'
            reason = '; '.join(sorted(diagnostics)) or 'Incomplete collection'
            rows.append(finding(run, document, kind, key, 'presence', bool(want),
                                None if unreliable else bool(got), result,
                                reason if unreliable else ''))
            if result != 'PASS':
                continue
            actual = properties(kind, got)
            for field, value in properties(kind, want).items():
                other = actual[field]
                message = ''
                if other is None:
                    result = 'NOT_EVALUATED'
                    message = reason if rule_error else 'Unsupported filter rule'
                else:
                    result = 'PASS' if value == other else 'MISMATCH'
                rows.append(finding(run, document, kind, key, field, value,
                                    other, result, message))
    return sorted(rows, key=ORDER)


def summary(rows):
    counts = dict.fromkeys(LEVELS, 0)
    for row in rows:
        counts[row['result']] += 1
    total = sum(counts[k] for k in ('PASS', 'MISSING', 'MISMATCH'))
    return dict(counts=counts, denominator=total,
                compliance=counts['PASS'] / float(total) if total else None)
