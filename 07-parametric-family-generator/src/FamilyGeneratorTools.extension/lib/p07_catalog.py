"""CSV v1. Preserve requested strings, compare decimal tuples exactly."""
import csv
import io
import re

from p07_files import digest, load, read

COLUMNS = ('width_mm', 'height_mm', 'depth_mm')
HEADER = ['type_name'] + list(COLUMNS)


def decimal_key(value):
    if not re.match(r'^-?[0-9]+(?:\.[0-9]+)?\Z', value):
        raise ValueError('INVALID_NUMBER')
    whole, _, fraction = value.partition('.')
    key = (whole.lstrip('0') or '0', fraction.rstrip('0'))
    if value.startswith('-') or key == ('0', ''):
        raise ValueError('NON_POSITIVE_DIMENSION')
    return key


def whitelist():
    configs = load('config/validated_configurations.json')['configurations']
    return set(tuple(decimal_key(str(row[c])) for c in COLUMNS) for row in configs)


def check_name(name, seen):
    if (not name.startswith('CAB_P07_') or not name[8:].strip() or
            name.strip() != name or re.search(r'[{}\[\]|;<>?\\:`~/*"\x00-\x1f\x7f]', name)):
        raise ValueError('INVALID_NAME')
    if name.lower() in seen:
        raise ValueError('DUPLICATE_NAME')
    seen.add(name.lower())


def parse(data, log):
    if data.startswith(b'\xef\xbb\xbf') or b'\r' in data or b'\0' in data:
        raise ValueError('Expected UTF-8 without BOM and LF line endings')
    decoded = data.decode('utf-8')
    reader = csv.reader(io.StringIO(decoded), strict=True)
    if next(reader, None) != HEADER:
        raise ValueError('Expected ' + ','.join(HEADER))
    allowed = whitelist()
    seen = set(n.lower() for n in load('config/seed_mapping.json')['existing_type_names'])
    rows = log['rows'] = []
    errors = []
    for fields in reader:
        row = dict(zip(HEADER, fields))
        row['line'] = reader.line_num
        rows.append(row)
        try:
            if len(fields) != len(HEADER):
                raise ValueError('WRONG_COLUMN_COUNT')
            check_name(fields[0], seen)
            key = []
            for col in COLUMNS:
                try:
                    key.append(decimal_key(row[col]))
                except ValueError as exc:
                    raise ValueError('%s %s' % (exc, col))
            if tuple(key) not in allowed:
                raise ValueError('UNAPPROVED_TUPLE')
            row['validation'] = 'ACCEPT'
        except ValueError as exc:
            row.update(validation='REJECT', error=str(exc))
            errors.append('Line %d: %s' % (reader.line_num, exc))
    if errors or not rows:
        raise ValueError('\n'.join(errors) or 'EMPTY_CATALOG')
    return rows


def catalog(path, log):
    log['stage'] = 'catalog'
    data = read(path)
    log['csv_sha256'] = digest(data)
    return parse(data, log)
