import sys
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src/FamilyGeneratorTools.extension/lib'))
import p07_files as files

DB = Mock(IFailuresPreprocessor=object, IFamilyLoadOptions=object)
with patch.dict(sys.modules, pyrevit=Mock(DB=DB)):
    import p07_seed as seed


class Fixtures(unittest.TestCase):
    def test_all_payloads(self):
        items = files.load('fixtures/manifest.json')['files']
        self.assertEqual(len(items), 37)
        for item in items:
            data = (ROOT / item['path']).read_bytes()
            self.assertEqual(len(data), item['bytes'])
            self.assertEqual(files.digest(data), item['sha256'], item['path'])
        self.assertEqual(len(files.inputs()), 6)

    def test_ambiguous_and_missing(self):
        p = Mock()
        p.Definition.Name = 'Width'
        for params in ([], [p, p]):
            self.assertRaises(ValueError, seed.unique, params, 'Width')

    def test_incompatible(self):
        rule = seed.MAPPING['parameters'][0]
        p = Mock(IsInstance=False, IsReadOnly=False, IsReporting=False,
                 IsDeterminedByFormula=False, Formula=None, StorageType=DB.StorageType.Double)
        for flag in ('IsInstance', 'IsReadOnly', 'IsReporting', 'IsDeterminedByFormula', 'Formula'):
            setattr(p, flag, True)
            self.assertRaises(ValueError, seed.identify, Mock(), p, rule)
            setattr(p, flag, False)
        p.Definition.GetDataType.return_value.Equals.return_value = False
        self.assertRaises(ValueError, seed.identify, Mock(), p, rule)
        p.Definition.GetDataType.return_value.Equals.return_value = True
        p.Definition.BuiltInParameter = DB.BuiltInParameter.INVALID
        self.assertRaises(ValueError, seed.identify, Mock(), p, rule)
