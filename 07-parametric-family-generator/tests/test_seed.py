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


class RoundTrip(unittest.TestCase):
    def test_binding_and_mismatch(self):
        class Identifier(int):
            def ToString(self):
                return 'TEST_ONLY'

        bip = Identifier(-500)
        p = Mock(IsInstance=False, IsReadOnly=False, IsReporting=False,
                 IsDeterminedByFormula=False, Formula=None, StorageType=DB.StorageType.Double)
        p.Id.Value = -500
        p.Definition.BuiltInParameter = bip
        manager = Mock()
        manager.GetParameter.return_value = p
        rule = seed.MAPPING['parameters'][0]
        with patch.object(DB, 'ParameterUtils') as utils, patch.object(DB, 'LabelUtils') as labels:
            utils.GetBuiltInParameter.return_value = bip
            utils.GetParameterTypeId.return_value.TypeId = 'test'
            labels.GetLabelFor.return_value = 'Width'
            self.assertEqual(seed.identify(manager, p, rule),
                             dict(enum='TEST_ONLY', id=-500, forge='test'))
            manager.GetParameter.return_value = None
            self.assertRaises(ValueError, seed.identify, manager, p, rule)

    def test_int_cases_unchanged(self):
        import csv
        with (ROOT / 'tests/expected_results.csv').open() as stream:
            cases = list(csv.DictReader(stream))
        self.assertEqual(len(cases), 8)
        self.assertTrue(all(c['actual_status'] == 'NOT_RUN' for c in cases))

    def test_inventory_and_category(self):
        doc = Mock(IsFamilyDocument=True, IsReadOnly=False, IsModifiable=False)
        doc.GetWarnings.return_value = []
        doc.OwnerFamily.FamilyCategory.Id.Value = 123
        with patch.object(DB, 'BuiltInCategory', OST_Casework=-1):
            with self.assertRaisesRegex(ValueError, 'Casework'):
                seed.inspect(doc, {})
            doc.OwnerFamily.FamilyCategory.Id.Value = -1
            doc.FamilyManager.Types = [Mock(Name='36"')]
            with self.assertRaisesRegex(ValueError, 'inventory'):
                seed.inspect(doc, {})
