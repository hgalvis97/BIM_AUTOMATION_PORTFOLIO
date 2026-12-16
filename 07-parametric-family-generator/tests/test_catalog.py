import csv
from decimal import Decimal
import unittest

from test_seed import ROOT, files
import p07_catalog as catalog


def fixture(name):
    return (ROOT / 'examples' / ('catalog_' + name + '.csv')).read_bytes()


class Catalog(unittest.TestCase):
    def test_approved(self):
        rows = catalog.parse(fixture('valid'), {})
        self.assertEqual(len(rows), 7)
        with (ROOT / 'tests/manual_observations.csv').open() as f:
            expected = list(csv.DictReader(f))
        self.assertEqual(len(expected), 7)
        for row, observed in zip(rows, expected):
            self.assertEqual(row['type_name'], observed['type_name'])
            for col in catalog.COLUMNS:
                self.assertEqual(Decimal(row[col]), Decimal(observed[col[:-2] + 'in']) * Decimal('25.4'))

    def test_row_expectations(self):
        with (ROOT / 'tests/catalog_row_expectations.csv').open() as f:
            expectations = list(csv.DictReader(f))
        for name, count in [('valid', 7), ('invalid', 3), ('mixed', 10)]:
            log = {}
            if name == 'valid':
                catalog.parse(fixture(name), log)
            else:
                self.assertRaises(ValueError, catalog.parse, fixture(name), log)
            self.assertEqual(len(log['rows']), count)
            for row in log['rows']:
                case = next(e for e in expectations if e['type_name'] == row['type_name'])
                self.assertEqual(row['validation'], case['expected_row_validation'])
                if row['validation'] == 'REJECT':
                    self.assertEqual(row['error'].split()[0], case['reason'])

    def test_strict(self):
        data = fixture('valid')
        for bad in (b'NaN', b'inf', b'1e3', b'', b'914.4mm', b'914,4', b'914.400000000000001',
                    b'1066.8', b'1219.2'):
            self.assertRaises(ValueError, catalog.parse, data.replace(b'914.4', bad, 1), {})
        for bad in (data[2:], b'\xef\xbb\xbf' + data, data.replace(b'\n', b'\r\n'),
                    data.splitlines()[0], data + b'\n', data + data.splitlines()[1]):
            self.assertRaises(ValueError, catalog.parse, bad, {})
        for name in (b'', b'36"', b'CAB_P07_', b'CAB_P07_Bad?', b'CAB_P07_w24_h34P5_d24'):
            self.assertRaises(ValueError, catalog.parse,
                              data.replace(b'CAB_P07_W36_H34p5_D24', name), {})

    def test_labels_are_not_dimensions(self):
        data = fixture('valid').replace(b'914.4', b'"914.400"').replace(b'W36', b'Label')
        self.assertEqual(catalog.parse(data, {})[0]['width_mm'], '914.400')
