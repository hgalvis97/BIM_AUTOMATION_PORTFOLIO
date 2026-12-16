import unittest
from types import SimpleNamespace as Obj
from unittest.mock import patch

from test_contract import contract
from p08_active import capture


class Active(unittest.TestCase):
    def test_no_project(self):
        result = capture(None, None, 'missing')
        contract.validate(result, True)
        self.assertEqual(result['extraction_status'], 'error')

    def test_guard(self):
        doc = Obj(IsValidObject=True, IsFamilyDocument=False, IsModified=True)

        def fake_views(db, model, data):
            data['collection_status'].update(templates='complete', filters='complete')

        def fake_bindings(db, model, data):
            data['collection_status']['project_parameters'] = 'complete'

        with patch('p08_active.extract_views', fake_views), patch(
                'p08_active.extract_bindings', fake_bindings):
            result = capture(None, doc, 'sample')
            contract.validate(result, True)
            self.assertEqual(result['extraction_status'], 'complete')
            self.assertTrue(doc.IsModified)

    def test_live_gate(self):
        import tempfile
        import json
        from pathlib import Path
        from p08_report import audit
        from test_contract import STANDARD
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            bad = audit(STANDARD, lambda: self.fail('Synthetic live read'),
                        root / 'bad', 'x', True, 'model')
            self.assertEqual(bad['counts']['ERROR'], 1)
            self.assertFalse((root / 'bad/inventory.json').exists())
            config = contract.parse(contract.read(STANDARD))
            config['provenance'] = 'REVIT_VERIFIED'
            path = root / 'mock.json'
            path.write_text(json.dumps(config))
            result = audit(path, lambda: capture(None, None, 'model'),
                           root / 'report', 'x', True, 'model')
            self.assertEqual(result['extraction_status'], 'error')
            self.assertEqual(result['counts']['ERROR'], 1)
