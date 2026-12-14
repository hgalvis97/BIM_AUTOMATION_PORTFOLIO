import os
from pyrevit import DB
from p07_files import digest, opened, read, working_copy
from p07_generate import generate, verify

FILENAME = 'P07_Cabinet.rfa'


def save(app, folder, log, rows):
    path = os.path.join(folder, FILENAME)
    with working_copy(app, folder, log['inputs']) as doc:
        generate(doc, log, rows)
        log['stage'] = 'save'
        if os.path.exists(path):
            raise ValueError('Output already exists')
        options = DB.SaveAsOptions()
        options.OverwriteExistingFile = False
        doc.SaveAs(path, options)
    log['stage'] = 'reopen'
    before = digest(read(path))
    with opened(app, path) as doc:
        values = verify(doc, log, rows)
    if digest(read(path)) != before:
        raise ValueError('Output changed during verification')
    for row in rows:
        row['actual_mm'] = values[row['type_name']]
    log.update(stage='complete', output_sha256=before, verified=len(values))
    return 'VALUES_VERIFIED'
