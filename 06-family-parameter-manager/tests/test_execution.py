import tempfile
import unittest
from contextlib import contextmanager
from pathlib import Path
from p06.plan import preview, Protected, Stop
from p06.writer import execute
from test_plan import META
from test_writer import Adapter


class Fake(Adapter):
    def __init__(self):
        super().__init__()
        self.inventory = {}
        self.failures = {}
        self.calls = []

    @contextmanager
    def open(self, path):
        self.fail = self.failures.get(Path(path).name, '')
        if self.fail == 'protected':
            raise Protected()
        if self.fail == 'invalid':
            raise IOError()
        if self.fail == 'reopen' and 'copies' in Path(path).parts:
            raise RuntimeError()
        self.calls.append(('open',path))
        meta, old = self.inventory.get(path, ([], {'a':None,'b':None}))
        try:
            yield [meta, old.copy()]
        finally:
            self.calls.append(('close',path))
            if self.fail == 'close':
                raise Stop('Close failed')

    def inspect(self, doc):
        return doc[0], doc[1].copy()

    def add(self, doc):
        super().add(doc)
        doc[0] = [META]

    def assign(self, doc, values):
        doc[1].update(values)
        if self.fail == 'set':
            raise RuntimeError()

    def save(self, doc, path):
        assert self.state == 'Committed'
        self.calls.append(('save',path))
        if self.fail == 'save':
            raise IOError()
        Path(path).write_bytes(b'synthetic')
        if self.fail == 'verify':
            doc[1]['a'] = 'wrong'
        if self.fail == 'metadata':
            doc[0] = []
        self.inventory[path] = self.inspect(doc)


class Scenario(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.out = str(self.root/'copies')
        self.api = Fake()
        self.job = dict(root=str(self.root), definition='canonical',
                        config=dict(modification_policy=dict(overwrite_existing=False),
                                    execution=dict(dry_run=False)),
                        targets={})
        for name in 'ABCD':
            rel = name+'.rfa'
            (self.root/rel).write_bytes(b'original')
            self.job['targets'][rel] = dict(a='001', b='002')


class Execution(Scenario):
    def test_save(self):
        for failure, status in [('set','ROLLED_BACK'),('commit','ROLLED_BACK'),
                                ('save','SAVE_FAILED'), ('verify','VERIFY_FAILED'),
                                ('reopen','VERIFY_FAILED'), ('metadata','VERIFY_FAILED'),
                                ('','COMMITTED_SAVED_VERIFIED')]:
            self.api.failures['A.rfa'] = failure
            item = preview(self.job,self.api)[0]
            log = {}
            execute(self.api,self.job,item,self.out,log)
            self.assertEqual(log['status'],status)
            path = Path(self.out,'A.rfa')
            if path.exists():
                execute(self.api,self.job,item,self.out,log)
                self.assertEqual(log['status'],'SAVE_FAILED')
                path.unlink()
            self.assertEqual((self.root/'A.rfa').read_bytes(),b'original')

    def test_changed(self):
        item = preview(self.job,self.api)[0]
        (self.root/'A.rfa').write_bytes(b'changed')
        with self.assertRaises(Stop):
            execute(self.api,self.job,item,self.out,{})
        self.assertEqual(self.api.state,'Uninitialized')
