import csv
import json
import os
from pathlib import Path
import unittest
from p06 import inputs
from p06.batch import batch
from p06.plan import preview, Stop
from test_execution import Scenario, META


class Resources(unittest.TestCase):
    def test_manifest(self):
        with open('tests/fixture_manifest.csv',encoding='utf8') as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(set(r['relative_path'] for r in rows)),13)
        for r in rows:
            p = Path(r['relative_path'])
            self.assertEqual(p.stat().st_size,int(r['file_size_bytes']))
            self.assertEqual(inputs.digest(p),r['copy_sha256'])
            self.assertEqual(r['source_sha256'],r['copy_sha256'])

    def test_matrix(self):
        with open('tests/expected_results.csv',encoding='utf8') as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(set(r['case_id'] for r in rows)),27)
        self.assertEqual(inputs.digest('docs/P05_EXPORT_CONTRACT_v1.md'),
                         '509b651b000875f00d65bcf4506c2626d173f92ca08b2e4b94fa0f0aca8e53e0')


class Safety(Scenario):
    def test_close(self):
        plan = preview(self.job,self.api)
        self.job['output'] = self.out
        self.api.failures['B.rfa']='close'
        _, rows, counts = batch(self.api,self.job,plan,lambda:self.job,True,lambda i:False)
        self.assertEqual(counts,dict(COMMITTED_SAVED_VERIFIED=1,ERROR=1,CANCELLED=2))
        self.assertIn('SAFETY_STOP',rows[1]['reason'])

    def test_five_positive_and_conflict(self):
        for name in ['E.rfa','F.rfa']:
            self.job['targets'][name] = dict(a='001',b='002')
            (self.root/name).write_bytes(b'synthetic')
        self.api.inventory[str(self.root/'F.rfa')] = ([dict(META,binding='instance')],{'a':None})
        self.api.inventory[str(self.root/'A.rfa')] = ([META],dict(a='',b='keep',other='unchanged'))
        self.job['output'] = self.out
        plan = preview(self.job,self.api)
        folder, rows, counts = batch(self.api,self.job,plan,lambda:self.job,True,lambda i:False)
        self.assertEqual(counts,dict(COMMITTED_SAVED_VERIFIED=5,CONFLICT=1))
        self.assertEqual(self.api.inventory[str(Path(folder,'copies','A.rfa'))][1],
                         dict(a='001',b='keep',other='unchanged'))
        self.assertEqual(len(list(inputs.rows(Path(folder,'changes.csv')))),7)

    def test_invalid_inputs(self):
        for data in ['{"a":1,"a":2}', '{"a":']:
            with self.assertRaises(ValueError):
                json.loads(data,object_pairs_hook=inputs.unique)
        for rel in ['C:/a.rfa','a\\b.rfa','/a.rfa','x/../a.rfa','x./a.rfa']:
            with self.assertRaises(ValueError):
                inputs.safe(str(self.root),rel)
        p = self.root/'v.csv'
        p.write_text('relative_path,type_name,new_value\na.rfa,b"c,x')
        with self.assertRaises(ValueError):
            inputs.requests(p,str(self.root))

    @unittest.skipIf(os.name=='nt','May require Windows symlink privileges')
    def test_link(self):
        (self.root/'linked').symlink_to(self.root)
        with self.assertRaises(ValueError):
            inputs.safe(str(self.root),'linked/A.rfa')
