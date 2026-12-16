import csv
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from test_seed import DB, files
from test_catalog import fixture, catalog
with patch.dict('sys.modules', pyrevit=Mock(DB=DB)):
    import p07_output as output


class Save(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.app = Mock(VersionNumber='2024', VersionName='test', VersionBuild='test')
        self.doc = self.app.OpenDocumentFile.return_value
        self.doc.SaveAs.side_effect = lambda path, options: Path(path).write_bytes(b'copy')
        for stub in (patch.object(files, 'OUTPUTS', tmp.name),
                     patch.object(output, 'generate'), patch.object(output, 'verify')):
            stub.start()
            self.addCleanup(stub.stop)
        output.verify.return_value = {r['type_name']: {c: float(r[c]) for c in catalog.COLUMNS}
                                      for r in catalog.parse(fixture('valid'), {})}

    def execute(self, name='valid'):
        def operation(folder, log):
            return output.save(self.app, folder, log, catalog.parse(fixture(name), log))
        folder, log = files.execute(self.app, 'test', operation)
        self.assertTrue(log['inputs_unchanged'])
        self.assertFalse((Path(folder) / 'seed-copy.rfa').exists())
        self.assertEqual(log, files.load(str(Path(folder) / 'manifest.json')))
        with (Path(folder) / 'generated_types.csv').open() as stream:
            self.rows = list(csv.DictReader(stream))
        return log

    def test_reopen(self):
        log = self.execute()
        self.assertEqual(log['status'], 'VALUES_VERIFIED')
        self.assertEqual(log['output_sha256'], files.digest(b'copy'))
        self.assertEqual(self.rows[1]['actual_width_mm'], '609.6')
        self.assertEqual(self.doc.Close.call_count, 2)
        for call in self.app.OpenDocumentFile.call_args_list:
            self.assertNotIn('sample-models', call.args[0])

    def test_invalid_and_mixed(self):
        for name, size in [('invalid', 3), ('mixed', 10)]:
            self.assertEqual(self.execute(name)['status'], 'FAILED')
            self.assertEqual(len(self.rows), size)
            self.app.OpenDocumentFile.assert_not_called()
            output.generate.assert_not_called()

    def test_save_error(self):
        self.doc.SaveAs.side_effect = IOError('denied')
        self.assertEqual(self.execute()['stage'], 'save')
        self.assertEqual(self.rows[0]['status'], 'FAILED')
        self.doc.Close.assert_called_once_with(False)

    def test_failed_reopen(self):
        output.verify.side_effect = ValueError('mismatch')
        log = self.execute()
        self.assertEqual(log['status'], 'FAILED')
        self.assertNotIn('output_sha256', log)
        self.assertEqual(self.rows[0]['actual_width_mm'], '')
