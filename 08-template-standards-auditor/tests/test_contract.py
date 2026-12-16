import os
import sys
import unittest

sys.path.insert(0, os.path.abspath('src/TemplateAuditTools.extension/lib'))
import p08_contract as contract

STANDARD = 'config/template_standard.json'
FIXTURE = 'tests/fixtures/synthetic_%s_inventory.json'


class Contracts(unittest.TestCase):
    def setUp(self):
        self.standard = contract.parse(contract.read(STANDARD))
        self.doc = contract.parse(contract.read(FIXTURE % 'reference'), True)

    def test_target(self):
        contract.parse(contract.read(FIXTURE % 'target'), True)

    def test_json(self):
        for raw in (b'{"a":{"x":1,"x":2}}', b'\xff', b'{',
                    b'\xef\xbb\xbf' + contract.read(STANDARD)):
            self.assertRaises(ValueError, contract.parse, raw)

    def test_types(self):
        for value in (True, 0, 100.0, '100', None):
            self.standard['templates'][0]['properties']['scale'] = value
            self.assertRaises(ValueError, contract.validate, self.standard)

    def test_invalid(self):
        for change in (lambda d: d.update(schema_version='2'),
                       lambda d: d.update(other=True),
                       lambda d: d.update(extraction_status='partial'),
                       lambda d: d['filters'].append(d['filters'][0]),
                       lambda d: d['filters'][0].update(rule_status='unsupported'),
                       lambda d: d['templates'][0].update(name='other'),
                       lambda d: d['templates'][2]['properties'].update(scale=5),
                       lambda d: d['project_parameters'][0].update(key='x', guid='x'),
                       lambda d: d['filters'][0]['rule'].update(case_sensitive=0),
                       lambda d: d['filters'][0].update(categories=['OST_Z', 'OST_A'])):
            self.setUp()
            change(self.doc)
            self.assertRaises(ValueError, contract.validate, self.doc, True)
