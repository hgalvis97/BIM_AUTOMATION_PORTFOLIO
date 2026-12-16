from test_execution import Scenario, META, preview
from p06.batch import batch
from pathlib import Path


class Batch(Scenario):
    def setUp(self):
        super().setUp()
        self.job['output'] = str(self.root/'runs')

    def process(self, confirmed=True, cancel=99, changed=False):
        plan = preview(self.job,self.api)
        return batch(self.api,self.job,plan,lambda: {} if changed else self.job,
                     confirmed,lambda i: i >= cancel)

    def test_mixed_and_repeat(self):
        self.api.failures['B.rfa'] = 'save'
        self.api.inventory[str(self.root/'C.rfa')] = ([dict(META,formula=True)],{'a':None})
        folder, rows, counts = self.process()
        self.assertEqual(counts, dict(COMMITTED_SAVED_VERIFIED=2,SAVE_FAILED=1,CONFLICT=1))
        self.assertTrue(all(r['source_hash']==r['final_source_hash'] for r in rows))
        self.job['root'] = str(Path(folder,'copies'))
        self.job['targets'] = {k:v for k,v in self.job['targets'].items() if k[0] in 'AD'}
        self.api.calls.clear()
        self.assertEqual(self.process()[2],dict(NO_CHANGE=2))
        self.assertFalse(any(k=='save' for k,p in self.api.calls))

    def test_cancel(self):
        self.assertEqual(self.process(False)[2],dict(CANCELLED=4))
        self.assertEqual(self.process(cancel=1)[2],dict(COMMITTED_SAVED_VERIFIED=1,CANCELLED=3))

    def test_preflight(self):
        self.api.failures.update({'A.rfa':'protected','B.rfa':'invalid'})
        self.assertEqual(self.process()[2],dict(SKIPPED=1,ERROR=1,COMMITTED_SAVED_VERIFIED=2))
        self.assertFalse(any(p.endswith('A.rfa') for k,p in self.api.calls))

    def test_stop(self):
        self.assertEqual(self.process(changed=True)[2],dict(ERROR=1,CANCELLED=3))
        self.api.failures['A.rfa']='rollback'
        self.assertEqual(self.process()[2],dict(ERROR=1,CANCELLED=3))

    def test_dry(self):
        self.job['config']['execution']['dry_run']=True
        self.assertIsNone(self.process())
        self.assertEqual(self.api.state,'Uninitialized')
        self.assertFalse(Path(self.job['output']).exists())
