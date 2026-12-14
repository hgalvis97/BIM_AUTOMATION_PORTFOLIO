"""Project-local, immutable inputs and per-run evidence."""
import hashlib
import json
import os
import shutil
import tempfile
from contextlib import contextmanager

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
SEED = 'sample-models/02-seed/cabinet-seed.rfa'
OUTPUTS = os.path.join(ROOT, 'outputs')


def read(path):
    with open(path, 'rb') as stream:
        return stream.read()


def digest(data):
    return hashlib.sha256(data).hexdigest().upper()


def load(path):
    return json.loads(read(os.path.join(ROOT, path)).decode('utf-8'))


def write_json(path, record):
    with open(path, 'wb') as stream:
        stream.write(json.dumps(record, ensure_ascii=True, indent=2,
                                sort_keys=True).encode('ascii'))


def inputs():
    files = load('fixtures/manifest.json')['files']
    hashes = {}
    for item in files:
        path = item['path']
        if path.endswith('.rfa') or path.startswith('config/'):
            data = read(os.path.join(ROOT, path))
            hashes[path] = digest(data)
            if len(data) != item['bytes'] or hashes[path] != item['sha256']:
                raise ValueError('M00 integrity failure: ' + path)
    project = load('config/project.json')
    if project['seed_path'] != SEED or project['catalog_unit'] != 'mm':
        raise ValueError('Unsupported seed or units')
    return hashes


@contextmanager
def working_copy(app, folder, hashes):
    path = os.path.join(folder, 'seed-copy.rfa')
    shutil.copyfile(os.path.join(ROOT, SEED), path)
    try:
        if digest(read(path)) != hashes[SEED]:
            raise ValueError('Seed copy mismatch')
        with opened(app, path) as doc:
            yield doc
    finally:
        if os.path.isfile(path):
            os.remove(path)


@contextmanager
def opened(app, path):
    doc = app.OpenDocumentFile(path)
    try:
        yield doc
    finally:
        if not doc.Close(False):
            raise RuntimeError('Could not close the private family document')


def execute(app, action, operation):
    if not os.path.isdir(OUTPUTS):
        os.makedirs(OUTPUTS)
    folder = tempfile.mkdtemp(prefix='p07_', dir=OUTPUTS)
    log = dict(run_id=os.path.basename(folder), action=action, status='FAILED',
               stage='preflight', warnings=[], geometry='NOT_RUN')
    try:
        log['version'] = app.VersionName
        log['build'] = app.VersionBuild
        if str(app.VersionNumber) != '2024':
            raise ValueError('Use Revit 2024.3 with English labels')
        log['inputs'] = inputs()
        result = operation(folder, log)
        log['status'] = result
    except Exception as exc:
        log['error'] = u'%s' % exc
    finally:
        try:
            log['inputs_unchanged'] = inputs() == log.get('inputs')
            if not log['inputs_unchanged']:
                raise ValueError('Input hashes changed')
        except Exception as exc:
            log.update(status='FAILED', integrity_error=u'%s' % exc)
        try:
            report(folder, log)
        except Exception as exc:
            log.update(status="FAILED", error=u"CSV report failed: %s" % exc)
        write_json(os.path.join(folder, 'manifest.json'), log)
    return folder, log


def report(folder, log):
    """Only reopened values populate actual columns. Preserve raw input in JSON."""
    columns = ('width_mm', 'height_mm', 'depth_mm')
    header = ['run_id', 'type_name', 'line', 'validation']
    for col in columns:
        header.extend(['requested_' + col, 'actual_' + col])
    header.extend(['status', 'error'])

    def cell(value):
        text = u'%s' % value
        if text.lstrip().startswith(('=', '+', '@', '-')):
            # Guard spreadsheet formulas in rejected input and exception strings.
            if not (text.startswith('-') and text[1:].replace('.', '', 1).isdigit()):
                text = u"'" + text
        return u'"' + text.replace('"', '""') + u'"'

    with open(os.path.join(folder, 'generated_types.csv'), 'wb') as stream:
        stream.write((','.join(header) + '\n').encode('utf-8'))
        for row in log.get('rows', []):
            fields = [log['run_id'], row.get('type_name', ''), row['line'],
                      row.get('validation', 'INCOMPLETE')]
            for col in columns:
                fields.extend([row.get(col, ''), row.get('actual_mm', {}).get(col, '')])
            fields.extend([log['status'], row.get('error') or log.get('error') or
                           log.get('integrity_error', '')])
            stream.write((u','.join(cell(v) for v in fields) + u'\n').encode('utf-8'))
