"""Standalone DTO and controlled API tests; never Revit acceptance evidence."""
import copy
import csv
import io
import json
import os
import sys
import tempfile
import unittest
from types import SimpleNamespace as NS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'src', 'FamilyAuditTools.extension', 'lib'))
from p05_family_audit.configuration import load_standards
from p05_family_audit.standards import evaluate, compliance
from p05_family_audit.inventory import read_inventory
from p05_family_audit.batch import audit
from p05_family_audit.exports import export_run, HEADERS
from test_m02 import ControlledAccess


class Checks(unittest.TestCase):
    def setUp(self):
        self.config = load_standards(os.path.join(ROOT, 'config', 'family_standards.json'))
        self.parameter = dict(parameter_key='shared:'+self.config['parameter_definition']['shared_guid'],
            name='Portfolio_ContentCode', shared_guid=self.config['parameter_definition']['shared_guid'],
            is_shared=True, binding='type', data_type='Text', family_ui_group='Identity Data', storage_type='String')
        self.inventory = dict(types=[dict(type_key='type:A', type_name='A'), dict(type_key='type:B', type_name='B')],
            parameters=[self.parameter], issues=[], parameter_list_complete=True,
            values=[dict(type_key='type:'+t, parameter_key=self.parameter['parameter_key'], value='Code', unit='', value_status='present') for t in ('A','B')])

    def failures(self):
        return [r['message'] for r in evaluate(self.inventory, self.config) if r['result']=='FAIL']

    def test_compliant_multiple_types(self):
        findings = evaluate(self.inventory, self.config)
        self.assertEqual(compliance(findings), 'PASS')
        self.assertEqual(len(findings), 8)

    def test_missing_has_no_secondary_failures(self):
        self.inventory['parameters'] = []
        self.assertEqual(self.failures(), ['MISSING_PARAMETER'])

    def test_each_metadata_violation(self):
        for field, value, code in [('shared_guid','conflict','GUID_MISMATCH'), ('binding','instance','WRONG_PARAMETER_SCOPE'),
             ('data_type','Integer','WRONG_DATA_TYPE'), ('family_ui_group','other','WRONG_PARAMETER_GROUP'),
             ('is_shared',False,'NOT_SHARED_PARAMETER')]:
            original = self.parameter[field]
            self.parameter[field] = value
            self.assertEqual(self.failures(), [code])
            self.parameter[field] = original

    def test_blank_and_unset_values_target_actual_type(self):
        self.inventory['values'][1]['value'] = ' \t '
        self.assertEqual(self.failures(), ['EMPTY_VALUE'])
        findings = evaluate(self.inventory, self.config)
        self.assertEqual([f['target_key'] for f in findings if f['result']=='FAIL'], ['type:B'])
        self.inventory['values'][1]['value_status'] = 'unset'
        self.assertEqual(self.failures(), ['EMPTY_VALUE'])

    def test_unknown_never_passes(self):
        self.parameter['shared_guid'] = None
        self.inventory['values'][0]['value_status'] = 'error'
        self.assertEqual(compliance(evaluate(self.inventory,self.config)), 'REVIEW')

    def test_ambiguous_name_never_passes(self):
        self.inventory['parameters'].append(copy.deepcopy(self.parameter))
        self.assertEqual(compliance(evaluate(self.inventory,self.config)), 'REVIEW')

    def test_no_types_requires_review(self):
        self.inventory['types'] = []
        self.assertEqual(compliance(evaluate(self.inventory,self.config)), 'REVIEW')

    def test_batch_exports_and_relations(self):
        with tempfile.TemporaryDirectory() as temp:
            # Windows forbids quotes in filenames. Exercise CSV escaping in a value.
            path = os.path.join(temp, 'á,x.rfa')
            quoted_value = 'Door, 24" x 80"'
            self.inventory['values'][0]['value'] = quoted_value
            with open(path, 'wb') as stream:
                stream.write(b'controlled bytes, not Revit')
            files = [dict(path=path, relative_path=os.path.basename(path))]
            run = audit(files, 'residential-library', self.config, ControlledAccess(), lambda doc:self.inventory)
            other = audit(files, 'residential-library', self.config, ControlledAccess(), lambda doc:self.inventory)
            self.assertEqual(run['families'][0]['file_id'], other['families'][0]['file_id'])
            self.assertEqual(run['counts'], {'COMPLETED':1})
            destination = export_run(run, temp)
            for table, header in HEADERS.items():
                with io.open(os.path.join(destination, table+'.csv'), encoding='utf-8', newline='') as stream:
                    rows = list(csv.DictReader(stream))
                    self.assertEqual(list(rows[0]), header.split(','))
                    if table == 'families':
                        self.assertEqual(rows[0]['relative_path'], os.path.basename(path))
                    if table == 'family_values':
                        self.assertEqual(rows[0]['value'], quoted_value)
                    self.assertTrue(all(row['file_id']==run['families'][0]['file_id'] for row in rows))
            with open(os.path.join(destination,'audit.json'), encoding='utf-8') as stream:
                self.assertEqual(json.load(stream)['families'][0]['relative_path'], os.path.basename(path))
            with self.assertRaises(OSError):
                export_run(run, temp)

    def test_cancel_records_every_file(self):
        files = [dict(path='must-not-open',relative_path=name) for name in ('a.rfa','b.rfa')]
        run = audit(files,'lib',self.config,ControlledAccess(),lambda doc:self.inventory,lambda:True)
        self.assertEqual(run['counts'],{'CANCELLED':2})

    def test_invalid_preflight_no_inventory(self):
        path = os.path.join(ROOT,'sample-models','03-edge-cases','invalid-family.rfa')
        access = ControlledAccess()
        access.info_error = ValueError('invalid file')
        run = audit([dict(path=path,relative_path='invalid-family.rfa')],'lib',self.config,access,lambda doc:self.inventory)
        result = run['families'][0]
        self.assertEqual(result['scan_status'],'ERROR')
        self.assertEqual(result['findings'][0]['rule_id'],'FILE_OPEN_ERROR')
        self.assertNotIn('inventory',result)
        self.assertEqual(access.open_calls,[])

    def test_inventory_adapter_plain_data_without_type_switch(self):
        class Identity:
            TypeId = 'stable-id'
            def Equals(self, other): return self is other
        text_id, group_id = Identity(), Identity()
        parameter = NS(Id=NS(Value=42), Definition=NS(Name='Code',GetDataType=lambda:text_id,GetGroupTypeId=lambda:group_id),
            IsShared=True, IsInstance=False, IsReadOnly=False, Formula=None, GUID='abc', StorageType=NS(ToString=lambda:'String'))
        types = [NS(Name='B',HasValue=lambda p:True,AsString=lambda p:'é'),NS(Name='A',HasValue=lambda p:False)]
        manager = NS(Types=types,Parameters=[parameter])
        db = NS(SpecTypeId=NS(String=NS(Text=text_id)),GroupTypeId=NS(IdentityData=group_id))
        result = read_inventory(NS(FamilyManager=manager),db)
        self.assertEqual([t['type_name'] for t in result['types']],['A','B'])
        self.assertEqual([v['value_status'] for v in result['values']],['unset','present'])
        self.assertEqual(json.loads(json.dumps(result)), result)
        self.assertFalse(hasattr(manager,'CurrentType'))

    def test_unknown_inventory_not_absent(self):
        self.inventory['parameters'] = []
        self.inventory['issues'] = [{'code':'PARAMETER_METADATA_ERROR'}]
        self.assertEqual(compliance(evaluate(self.inventory,self.config)), 'REVIEW')

    def test_batch_close_failure_stops_remaining_files(self):
        with tempfile.TemporaryDirectory() as temp:
            path = os.path.join(temp,'a.rfa')
            with open(path,'wb') as stream: stream.write(b'controlled')
            access = ControlledAccess()
            access.close_result = False
            run = audit([dict(path=path,relative_path=name) for name in ('a.rfa','b.rfa')],
                        'lib',self.config,access,lambda doc:self.inventory)
            self.assertEqual(run['counts'],{'ERROR':1,'CANCELLED':1})
            self.assertEqual(len(access.open_calls),1)

    def test_batch_read_failure_isolated(self):
        with tempfile.TemporaryDirectory() as temp:
            path = os.path.join(temp,'a.rfa')
            with open(path,'wb') as stream: stream.write(b'controlled')
            calls = [0]
            def reader(doc):
                calls[0] += 1
                if calls[0] == 1: raise ValueError('controlled read failure')
                return self.inventory
            run = audit([dict(path=path,relative_path=name) for name in ('a.rfa','b.rfa')],
                        'lib',self.config,ControlledAccess(),reader)
            self.assertEqual(run['counts'],{'ERROR':1,'COMPLETED':1})
