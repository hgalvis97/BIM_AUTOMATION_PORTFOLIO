import json
import unittest
from unittest.mock import Mock, patch

from test_seed import DB, files
from test_catalog import fixture, catalog
with patch.dict('sys.modules', pyrevit=Mock(DB=DB)):
    import p07_generate as gen
    import p07_transaction as tx


class Batch(unittest.TestCase):
    def setUp(self):
        self.log = dict(warnings=[])
        self.rows = catalog.parse(fixture('valid'), self.log)
        self.doc = Mock()
        self.manager = self.doc.FamilyManager
        self.tx = DB.Transaction.return_value
        self.tx.reset_mock()
        s = DB.TransactionStatus
        self.tx.Start.return_value = self.tx.GetStatus.return_value = s.Started
        self.tx.RollBack.return_value = s.RolledBack
        self.tx.Commit.return_value = s.Committed
        DB.UnitUtils.ConvertToInternalUnits.side_effect = lambda x, unit: x / 304.8
        DB.UnitUtils.ConvertFromInternalUnits.side_effect = lambda x, unit: x * 304.8
        self.dims = {col: col for col in gen.COLUMNS}

        def new(name):
            t = Mock(Name=name)
            self.manager.CurrentType = t
            values = {}
            t.AsDouble.side_effect = values.get
            self.manager.Set.side_effect = values.__setitem__
            return t

        self.manager.NewType.side_effect = new
        for fn, result in [('inspect', ({'36"': Mock()}, self.dims)),
                           ('snapshot', {}), ('verify', {})]:
            stub = patch.object(gen, fn, return_value=result)
            stub.start()
            self.addCleanup(stub.stop)

    def test_seven(self):
        self.assertEqual(gen.generate(self.doc, self.log, self.rows), 'BATCH_CHECKED')
        self.assertEqual(self.manager.Set.call_count, 21)
        self.assertEqual(self.doc.Regenerate.call_count, 7)
        self.assertEqual(self.log['transaction'], 'COMMITTED')

    def test_probe(self):
        self.assertEqual(gen.generate(self.doc, self.log, self.rows, True), 'ROLLBACK_CHECKED')
        self.manager.NewType.assert_called_once()
        self.tx.RollBack.assert_called_once()
        self.tx.Commit.assert_not_called()
        gen.verify.assert_called_once_with(self.doc, self.log, [])

    def test_failed_regeneration(self):
        self.doc.Regenerate.side_effect = [None, RuntimeError('regen')]
        self.assertRaises(RuntimeError, gen.generate, self.doc, self.log, self.rows)
        self.tx.RollBack.assert_called_once()
        self.tx.Commit.assert_not_called()
        self.assertEqual(self.manager.NewType.call_count, 2)

    def test_bad_readback(self):
        DB.UnitUtils.ConvertFromInternalUnits.side_effect = lambda x, unit: float('nan')
        self.assertRaises(ValueError, gen.generate, self.doc, self.log, self.rows)
        self.tx.RollBack.assert_called_once()

    def test_warning_veto(self):
        accessor = Mock()
        accessor.GetFailureMessages.return_value = [Mock(GetDescriptionText=lambda: 'constraint')]
        result = tx.RejectFailures(self.log).PreprocessFailures(accessor)
        self.assertEqual(result, DB.FailureProcessingResult.ProceedWithRollBack)
        self.assertEqual(self.log['warnings'], ['constraint'])

    def test_duplicate_never_starts(self):
        self.assertRaises(ValueError, gen.generate, self.doc, self.log, self.rows * 2)
        self.tx.Start.assert_not_called()

    def test_failed_commit(self):
        self.tx.Commit.return_value = DB.TransactionStatus.RolledBack
        self.assertRaises(RuntimeError, gen.generate, self.doc, self.log, self.rows)
        self.assertNotEqual(self.log['transaction'], 'COMMITTED')


class Retention(unittest.TestCase):
    def test_material_id_json(self):
        p = Mock(StorageType=DB.StorageType.ElementId)
        p.Definition.Name = 'Cabinet Material'
        t = Mock()
        for number in (1106920, 4294967297):
            wrapped = Mock()
            wrapped.__int__ = Mock(return_value=number)
            t.AsElementId.return_value.Value = wrapped
            retained = gen.retained_values(t, [p])
            self.assertEqual(json.loads(json.dumps(retained)),
                             {'Cabinet Material': number})

    def test_changed_material(self):
        p = Mock(StorageType=DB.StorageType.ElementId)
        p.Definition.Name = 'Handle Material'
        t = Mock()
        t.AsElementId.return_value.Value = 7
        retained = gen.retained_values(t, [p])
        self.assertEqual(retained, {'Handle Material': 7})
        t.AsElementId.return_value.Value = 9
        dims = {key: 100 for key in gen.COLUMNS}
        log = dict(original={'36"': dict(dimensions=dims, retained=retained)})
        with patch.object(gen, 'inspect', return_value=({'36"': t}, {})), \
                patch.object(gen, 'protected', return_value=[p]), \
                patch.object(gen, 'measured', return_value=dims):
            self.assertRaisesRegex(ValueError, 'material changed', gen.verify, Mock(), log, [])
