import csv
import json
import tempfile
import unittest
from pathlib import Path

from test_contract import contract, STANDARD, FIXTURE
from p08_compare import compare, summary
from p08_report import audit, write_csv


def decode(path):
    raw = path.read_bytes()
    assert raw.startswith(b'\xef\xbb\xbf') and raw.endswith(b'\r\n')
    assert b'\n' not in raw.replace(b'\r\n', b'')
    with path.open(encoding='utf-8-sig', newline='') as stream:
        return [{k: json.loads(v) for k, v in row.items()} for row in csv.DictReader(stream)]


class Audit(unittest.TestCase):
    def setUp(self):
        self.std = contract.parse(contract.read(STANDARD))
        self.doc = contract.parse(contract.read(FIXTURE % 'reference'), True)
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def rows(self):
        return compare(self.std, self.doc, 'test')

    def test_oracle(self):
        with open('tests/expected_results.csv', newline='') as stream:
            expected = [row[:5] for row in list(csv.reader(stream))[1:]]
        self.assertEqual(len(expected), 37)
        actual = []
        for case in ('reference', 'target'):
            folder = self.root / case
            result = audit(STANDARD, FIXTURE % case, folder, 'fixed')
            self.assertEqual(result['compliance'], 1 if case == 'reference' else 11/16)
            rows = decode(folder / 'template_findings.csv')
            actual.extend([[row[k] for k in ('document_key', 'component_kind',
                           'component_key', 'rule_id', 'result')] for row in rows])
            for prefix, size in [('template', 3), ('binding', 1), ('filter', 2)]:
                self.assertEqual(len(decode(folder / (prefix + '_inventory.csv'))), size)
            second = self.root / (case + '2')
            audit(STANDARD, FIXTURE % case, second, 'fixed')
            for file in folder.iterdir():
                self.assertEqual(file.read_bytes(), (second / file.name).read_bytes())
        self.assertEqual(expected, actual)

    def test_identities(self):
        self.doc['filters'][0].update(key='new', name='new')
        guid = 'a' + self.doc['project_parameters'][0]['guid'][1:]
        self.doc['project_parameters'][0].update(key=guid, guid=guid)
        item = self.doc['templates'][0]
        item.update(key=item['name'] + '|ThreeD', view_type='ThreeD')
        del item['properties']['scale']
        for kind in contract.KINDS:
            diff = [(r['rule_id'], r['result']) for r in self.rows()
                    if r['component_kind'] == kind and r['result'] != 'PASS']
            self.assertEqual(sorted(diff), [('presence', 'EXTRA'), ('presence', 'MISSING')])

    def test_partial(self):
        self.doc['extraction_status'] = 'partial'
        self.doc['collection_status']['templates'] = 'partial'
        key = self.doc['templates'].pop()['key']
        self.doc['errors'].append(dict(component_kind='template', component_key=key,
                                       code='uncontrolled', message='detail'))
        self.doc['templates'].pop()
        rows = [r for r in self.rows() if r['component_kind'] == 'template']
        self.assertEqual(len(rows), 5)
        self.assertEqual(summary(rows)['counts']['NOT_EVALUATED'], 2)
        self.doc['errors'][0]['component_key'] = None
        self.assertEqual(summary(self.rows())['counts']['NOT_EVALUATED'], 3)

    def test_rule_failure(self):
        row = self.doc['filters'][0]
        row.update(rule_status='error', rule=None)
        self.doc.update(extraction_status='partial')
        self.doc['collection_status']['filters'] = 'partial'
        self.doc['errors'].append(dict(component_kind='filter', component_key=row['key'],
                                       code='RULE_ERROR', message='Read failed'))
        self.assertEqual(summary(self.rows())['counts']['PASS'], 18)
        self.assertEqual(self.rows()[2]['result'], 'NOT_EVALUATED')

    def test_fatal(self):
        self.doc.update(extraction_status='error',
                        errors=[dict(component_kind='document', component_key=None,
                                     code='fatal', message='unavailable')])
        self.assertEqual(self.rows()[0]['rule_id'], 'extraction')
        self.assertIsNone(summary(self.rows())['compliance'])
        result = audit('missing', FIXTURE % 'target', self.root / 'bad', 'x')
        self.assertEqual(result['counts']['ERROR'], 1)
        self.assertIsNone(result['compliance'])

    def test_types(self):
        self.doc['project_parameters'][0]['data_type'] = 'revit:other'
        self.doc['filters'][0]['rule']['value'] = 'review'
        self.assertEqual(summary(self.rows())['counts']['MISMATCH'], 2)

    def test_cells(self):
        path = self.root / 'cells.csv'
        rows = [dict(value=v) for v in ('=1,"Ω"\r\nñ', '+1', '', None, False, 1,
                                        ['a'], {'a': 0})]
        write_csv(path, 'value', rows)
        self.assertEqual(decode(path), rows)
