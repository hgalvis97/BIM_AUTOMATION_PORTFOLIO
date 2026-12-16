import copy
import json
import tempfile
import unittest
from pathlib import Path
from p06 import inputs, plan

META = dict(name=inputs.NAME, guid=inputs.GUID, shared=True, binding='type',
            text=True, identity=True, formula=False, writable=True)


class Planning(unittest.TestCase):
    def test_policy(self):
        old = dict(a=None, b='', c=' ', d='x', e='y')
        wanted = dict.fromkeys(old, 'x')
        actions = plan.decide(([META], old), wanted, False)
        self.assertEqual([a['operation'] for a in actions], ['SET']*3 + ['NO_CHANGE','SKIP'])
        self.assertEqual([a['old_status'] for a in actions[:2]], ['unset','empty'])
        self.assertEqual(plan.decide(([META], old), wanted, True)[-1]['operation'], 'SET')

    def test_conflicts(self):
        for k,v in dict(guid='2a34579b-a651-42e1-ba25-6deb7bf530f6',
                        binding='instance', text=False, identity=False, shared=False,
                        formula=True, writable=False).items():
            result = plan.decide(([dict(META, **{k:v})], {'a':None}), {'a':'x'}, True)
            self.assertEqual(result[0]['operation'], 'CONFLICT')
            self.assertEqual(result[1]['reason'], 'FAMILY_BLOCKED')

    def test_coverage(self):
        for types in ({}, {'a':None,'b':None}, {'z':None}):
            self.assertEqual(plan.decide(([], types), {'a':'x'}, False)[0]['operation'], 'CONFLICT')
        self.assertEqual([r['operation'] for r in plan.decide(([], {'a':None}),
                         {'a':'x'}, False)], ['ADD','SET'])

    def test_inputs(self):
        cfg = json.loads(Path('config/change_rules.json').read_text(encoding='utf-8-sig'))
        # Isolate loader inputs; the approved real CSV may contain valid values.
        with tempfile.TemporaryDirectory() as root:
            config_path = Path(root, 'config/change_rules.json')
            definition = Path(root, cfg['parameter_definition']['definition_file'])
            values = Path(root, cfg['inputs']['values_csv'])
            for path in (config_path, definition, values):
                path.parent.mkdir(parents=True, exist_ok=True)
            config_path.write_text(json.dumps(cfg), encoding='utf8')
            definition.write_bytes(Path(cfg['parameter_definition']['definition_file']).read_bytes())
            values.write_text('relative_path,type_name,new_value\n', encoding='utf8')
            with self.assertRaisesRegex(ValueError, 'No requested'):
                inputs.load(root)
            values.write_text('relative_path,type_name,new_value\n'
                              'Synthetic-Input.rfa,Synthetic Type,001\n', encoding='utf8')
            self.assertEqual(inputs.load(root)['targets'],
                             {'Synthetic-Input.rfa': {'Synthetic Type': '001'}})
        for bad in (dict(cfg, extra=True), dict(cfg, schema_version='2'),
                    dict(cfg, execution=dict(cfg['execution'], overwrite_output=0))):
            with self.assertRaises(ValueError):
                inputs.validate(bad)
        with tempfile.TemporaryDirectory() as root:
            p = Path(root,'x.csv')
            header = 'relative_path,type_name,new_value\n'
            for data in ('../a.rfa,a,x','A.rfa,a,x\na.rfa,b,y','x.rfa,t, ',
                         'x.rfa,a,x\nx.rfa,a,x','x.rfa,x','x.rfa,t,y,z'):
                p.write_text(header+data)
                with self.assertRaises(ValueError):
                    inputs.requests(p,root)
            p.write_text(header+'x.rfa,"a""",001',encoding='utf-8-sig')
            self.assertEqual(inputs.requests(p,root), {'x.rfa':{'a"':'001'}})
