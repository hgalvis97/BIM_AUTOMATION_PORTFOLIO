import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

from test_seed import DB, files
with patch.dict('sys.modules', pyrevit=Mock(DB=DB)):
    import p07_place as place


class Placement(unittest.TestCase):
    def setUp(self):
        self.doc = Mock(IsFamilyDocument=False, IsModifiable=False, PathName='',
                        IsReadOnly=False, IsWorkshared=False)
        self.doc.ActiveView.ViewType = DB.ViewType.FloorPlan
        self.doc.Title = 'Project3'
        self.doc.ActiveView.GenLevel.Name = 'Level 1'
        self.doc.GetWarnings.return_value = []
        self.families = DB.FilteredElementCollector.return_value.OfClass
        self.families.return_value = []

    def test_graphical_floor_plan_with_browser_focus(self):
        graphical = Mock(ViewType=DB.ViewType.FloorPlan)
        self.doc.ActiveView.ViewType = DB.ViewType.ProjectBrowser
        log = {}
        self.assertEqual(place.destination(self.doc, log, graphical),
                         graphical.GenLevel)
        self.assertFalse(log['destination']['NotFloorPlan'])

    def test_graphical_3d_is_rejected(self):
        graphical = Mock(ViewType=DB.ViewType.ThreeD)
        self.assertRaisesRegex(ValueError, 'NotFloorPlan',
                               place.destination, self.doc, {}, graphical)
        self.doc.LoadFamily.assert_not_called()

    def test_disposable_only(self):
        self.assertEqual(place.destination(self.doc), self.doc.ActiveView.GenLevel)
        self.doc.PathName = 'real.rvt'
        log = {}
        self.assertRaisesRegex(ValueError, 'HasDocumentPath',
                               place.destination, self.doc, log)
        self.assertTrue(log['destination']['HasDocumentPath'])
        self.doc.LoadFamily.assert_not_called()

    def test_no_replacement(self):
        self.families.return_value = [Mock(Name='P07_CABINET')]
        self.assertRaisesRegex(ValueError, 'already loaded', place.destination, self.doc)

        options = place.NoReplacement()
        self.assertFalse(options.OnFamilyFound(True, None))
        self.assertFalse(options.OnSharedFamilyFound(None, True, None, None))

    def test_changed_file(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(place, 'OUTPUTS', tmp):
            folder = Path(tmp) / 'p07_run'
            folder.mkdir()
            path = folder / place.FILENAME
            path.write_bytes(b'changed')
            files.write_json(folder / 'manifest.json', dict(
                inputs={}, inputs_unchanged=True, output_sha256='old', status='VALUES_VERIFIED'))
            self.assertRaises(ValueError, place.source, str(path), {})

    @patch.object(place, 'load_new')
    @patch.object(place, 'symbols_for')
    @patch.object(place, 'source')
    def test_three_representatives(self, source, symbols, load):
        configs = files.load('config/validated_configurations.json')['configurations']
        expected = {r['type_name']: r for r in configs}
        source.return_value = (dict(run_id='test', output_sha256='abc'), expected)
        symbols.return_value = {n: Mock() for n in expected}
        identifiers = iter((371878, 4294967297, 371880))
        def create(point, symbol, level, kind):
            instance = Mock(Symbol=symbol)
            wrapped_id = Mock()
            wrapped_id.__int__ = Mock(return_value=next(identifiers))
            instance.Id.Value = wrapped_id
            instance.get_BoundingBox.return_value = Mock(
                Max=Mock(X=1, Y=1, Z=1), Min=Mock(X=0, Y=0, Z=0))
            return instance
        self.doc.Create.NewFamilyInstance.side_effect = create
        tx = DB.Transaction.return_value
        tx.Start.return_value = DB.TransactionStatus.Started
        tx.Commit.return_value = DB.TransactionStatus.Committed
        log = dict(inputs={}, warnings=[])
        self.assertEqual(place.place(self.doc, 'test', log), 'PLACED')
        self.assertEqual(len(log['placements']), 3)
        saved = json.loads(json.dumps(log))
        self.assertEqual(sorted(saved['placements'].values()),
                         [371878, 371880, 4294967297])
        self.doc.Save.assert_not_called()
