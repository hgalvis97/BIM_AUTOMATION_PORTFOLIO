from __future__ import unicode_literals
import csv
import hashlib
import io
import json
import os
import re
import sys

NAME = 'Portfolio_ContentCode'
GUID = 'f19af914-3a22-451e-b58d-4f82c4903b87'
GROUP = 'Portfolio_Standards'
PY2 = sys.version_info[0] == 2
text = type(u'')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for block in iter(lambda: f.read(262144), b''):
            h.update(block)
    return h.hexdigest()


def safe(root, relative):
    require(isinstance(relative, text) and relative, 'Expected relative path')
    path = os.path.abspath(root)
    for part in relative.split('/'):
        require(part and part == part.rstrip('. ') and
                not re.search(r'[\\:*?"<>|\x00-\x1f]', part) and
                not re.match(r'^(con|prn|aux|nul|com[0-9]|lpt[0-9])(\.|$)', part, re.I),
                'Unsafe path component')
        path = os.path.join(path, part)
        if sys.platform == 'cli' or 'IronPython' in sys.version:
            from System.IO import File, Directory, FileAttributes
            if File.Exists(path) or Directory.Exists(path):
                require(not File.GetAttributes(path).HasFlag(FileAttributes.ReparsePoint),
                        'Reparse point')
        else:
            require(not os.path.islink(path) and not getattr(os.path, 'isjunction',
                    lambda p: False)(path), 'Linked path')
    return path


def unique(pairs):
    require(len(dict(pairs)) == len(pairs), 'Duplicate JSON key')
    return dict(pairs)


def validate(cfg):
    # Exact keys, including all immutable safety switches.
    policy = cfg['modification_policy']
    execution = cfg['execution']
    inputs = cfg['inputs']
    definition = cfg['parameter_definition']
    for flag in (policy['overwrite_existing'], execution['dry_run']):
        require(type(flag) is bool, 'Boolean required')
    expected = {
        'schema_version': '1.0.0',
        'parameter_definition': dict(name=NAME, shared_guid=GUID,
            definition_file=definition['definition_file'], definition_group=GROUP,
            data_type='Text', binding='type', family_ui_group='Identity Data'),
        'inputs': dict(family_root=inputs['family_root'], values_csv=inputs['values_csv']),
        'modification_policy': dict(add_missing=True, populate_empty=True,
            overwrite_existing=policy['overwrite_existing'], conflict_scope='family',
            incompatible_guid='block', incompatible_scope='block',
            incompatible_data_type='block', formula='block', non_writable='block',
            allow_replace=False, allow_delete=False, allow_rename=False,
            allow_scope_conversion=False),
        'execution': dict(dry_run=execution['dry_run'], require_confirmation=True,
            transaction_scope='family', recheck_source_hash=True, preserve_sources=True,
            save_independent_copies=True, overwrite_output=False,
            verify_by_reopening=True, output_root=execution['output_root'])}
    require(json.dumps(expected, sort_keys=True) == json.dumps(cfg, sort_keys=True),
            'Unsupported configuration or policy')


def checked_lines(stream):
    # csv.reader(strict=True) still accepts quotes inside unquoted fields.
    state = 'start'
    for line in stream:
        for c in line:
            if state == 'quoted':
                if c == '"':
                    state = 'end'
            elif c in ',\r\n':
                state = 'start'
            elif c == '"':
                require(state != 'plain', 'Unexpected CSV quote')
                state = 'quoted'
            else:
                require(state != 'end', 'Trailing CSV text')
                state = 'plain'
        yield line.encode('utf8') if PY2 else line
    require(state != 'quoted', 'Unclosed CSV field')


def rows(path):
    with io.open(path, encoding='utf-8-sig', newline='') as f:
        lines = checked_lines(f)
        for row in csv.reader(lines, strict=True):
            yield [v.decode('utf8') for v in row] if PY2 else row


def requests(path, root):
    data = rows(path)
    require(next(data, None) == ['relative_path', 'type_name', 'new_value'],
            'Invalid CSV header')
    targets, paths = {}, {}
    for row in data:
        require(len(row) == 3 and all(v.strip() and '\x00' not in v for v in row),
                'Expected three nonblank cells')
        rel, key, value = row
        safe(root, rel)
        require(rel.lower().endswith('.rfa') and
                paths.setdefault(rel.lower(), rel) == rel, 'Invalid or ambiguous RFA')
        require(key not in targets.setdefault(rel, {}), 'Duplicate target')
        targets[rel][key] = value
    require(targets, 'No requested values in CSV')
    return targets


def load(base):
    path = safe(base, 'config/change_rules.json')
    with io.open(path, encoding='utf-8-sig') as f:
        cfg = json.load(f, object_pairs_hook=unique)
    validate(cfg)
    root = safe(base, cfg['inputs']['family_root'])
    output = safe(base, cfg['execution']['output_root'])
    values = safe(base, cfg['inputs']['values_csv'])
    definition = safe(base, cfg['parameter_definition']['definition_file'])
    with io.open(definition, encoding='utf-16') as f:
        records = [line.rstrip('\r\n').split('\t') for line in f]
    groups = [r[1] for r in records if r[0] == 'GROUP' and r[2] == GROUP]
    params = [r for r in records if r[0] == 'PARAM' and
              (r[1].lower() == GUID or r[2].lower() == NAME.lower())]
    require(len(groups) == len(params) == 1 and params[0][1:4] == [GUID, NAME, 'TEXT']
            and params[0][5] == groups[0], 'Definition mismatch')
    return dict(config=cfg, root=root, output=output, definition=definition,
                hashes=[digest(p) for p in (path, values, definition)],
                targets=requests(values, root))
