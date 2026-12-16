"""Standalone runtime syntax and real CSV smoke check. No Revit imports."""
import os
import sys
import tempfile
import shutil

root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
src = os.path.join(root, 'src', 'FamilyGeneratorTools.extension')
sys.path.insert(0, os.path.join(src, 'lib'))
import p07_catalog as catalog
import p07_files as files

for path, dirs, names in os.walk(src):
    for name in names:
        if name.endswith('.py'):
            target = os.path.join(path, name)
            compile(files.read(target).decode('utf-8'), target, 'exec')

assert len(files.inputs()) == 6
folder = tempfile.mkdtemp()
try:
    for name, size in [('valid', 7), ('invalid', 3), ('mixed', 10)]:
        log = dict(run_id='smoke', status='TEST_ONLY')
        try:
            catalog.catalog(os.path.join(root, 'examples', 'catalog_' + name + '.csv'), log)
            assert name == 'valid'
        except ValueError:
            assert name != 'valid'
            assert [r['error'].split()[0] for r in log['rows'] if 'error' in r] == [
                'NON_POSITIVE_DIMENSION', 'NON_POSITIVE_DIMENSION', 'INVALID_NUMBER']
        assert len(log['rows']) == size
        files.report(folder, log)
        files.write_json(os.path.join(folder, 'manifest.json'), log)
        assert len(files.read(os.path.join(folder, 'generated_types.csv')).splitlines()) == size + 1
        print('%s: %d rows checked' % (name, size))
finally:
    shutil.rmtree(folder)
