# -*- coding: utf-8 -*-
"""Validate declarative rule selections before accessing model parameters."""

from smartqa.qa_rules import get_rules, OPENINGS, HOSTS, outcome, review


DEPENDENCIES = {'DIM-002': 'DIM-001', 'DIM-004': 'DIM-003',
                'DIM-006': 'DIM-005', 'AREA-002': 'AREA-001'}
IDENTITY_IDS = ('ID-001', 'ID-002', 'ID-003')
DEFAULT_IDS = tuple(rule['rule_id'] for rule in get_rules())
COMMENTS_ID = 'TXT-001'


def required_comments(record, context):
    value = record['parameters']['Comments']
    if value['state'] == 'VALUE':
        return outcome('PASS')
    if value['state'] == 'EMPTY':
        return outcome('FAIL', 'ERROR', 'Missing Comments', 'Required instance Comments is blank.')
    return review('Comments unavailable', value['state'] + ': ' + value['detail'])


def build_profile(name, rule_ids, selected_categories, comments_categories=(), add_dependencies=False):
    rules = get_rules()
    if any(rule_id not in DEFAULT_IDS for rule_id in rule_ids):
        raise ValueError('The profile contains an unknown base rule ID.')
    requested = set(rule_ids)
    if len(requested) != len(rule_ids):
        raise ValueError('The profile repeats a rule ID.')
    added = []
    for rule_id in rule_ids:
        dependency = DEPENDENCIES.get(rule_id)
        if dependency and dependency not in requested:
            if not add_dependencies:
                raise ValueError('{} requires {}.'.format(rule_id, dependency))
            requested.add(dependency)
            added.append(dependency)
    applicable = set(selected_categories)
    rules = [rule for rule in rules if rule['rule_id'] in requested
             and applicable.intersection(rule['supported_categories'])]
    comments = sorted(applicable.intersection(comments_categories))
    if comments:
        rules.append({'rule_id': COMMENTS_ID, 'name': 'Required instance Comments',
                      'supported_categories': tuple(comments), 'parameter_key': 'Comments',
                      'default_severity': 'ERROR', 'expected_condition': 'Non-empty instance Comments',
                      'enabled_by_default': True, 'scope': 'HOST_CATEGORY', 'evaluate': required_comments})
    if not rules:
        raise ValueError('Choose at least one rule that applies to the selected categories.')
    return {'name': name, 'version': '1', 'rules': rules, 'added_dependencies': added,
            'comments_categories': comments}


def parse_profile(data, selected_categories):
    if not isinstance(data, dict) or set(data) - {'schema_version', 'name', 'rules', 'required_comments'}:
        raise ValueError('Use the schema_version, name, rules and optional required_comments fields.')
    if type(data.get('schema_version')) is not int or data['schema_version'] != 1:
        raise ValueError('Expected schema_version 1.')
    name = data.get('name')
    if not isinstance(name, basestring) or not name.strip() or len(name) > 60 or any(ord(c) < 32 for c in name):
        raise ValueError('Provide a profile name of 1 to 60 characters.')
    rule_ids = data.get('rules')
    comments = data.get('required_comments', [])
    if not isinstance(rule_ids, list) or any(not isinstance(rule_id, basestring) for rule_id in rule_ids):
        raise ValueError('rules must be an array of rule IDs.')
    if (not isinstance(comments, list) or any(category not in OPENINGS + HOSTS for category in comments)
            or len(set(comments)) != len(comments)):
        raise ValueError('required_comments must contain unique supported category names.')
    return build_profile(u'Custom: ' + name.strip(), rule_ids, selected_categories, comments)


def load_profile(path, selected_categories):
    import json
    from System.IO import File, FileInfo
    from System.Text import UTF8Encoding

    def unique_keys(pairs):
        obj = dict(pairs)
        if len(obj) != len(pairs):
            raise ValueError('Profile JSON contains a duplicate field.')
        return obj

    if FileInfo(path).Length > 32768:
        raise ValueError('Profile JSON must be at most 32 KB.')
    content = File.ReadAllText(path, UTF8Encoding(False, True))
    try:
        data = json.loads(content, object_pairs_hook=unique_keys)
    except ValueError:
        raise ValueError('Profile JSON is invalid or contains duplicate fields.')
    return parse_profile(data, selected_categories)
