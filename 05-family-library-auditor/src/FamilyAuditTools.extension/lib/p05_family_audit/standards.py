# -*- coding: utf-8 -*-
"""Pure standards evaluation; inspection success never implies compliance."""

def evaluate(inventory, config):
    expected = config['parameter_definition']
    parameters = inventory['parameters']
    canonical = [p for p in parameters if p.get('shared_guid') == expected['shared_guid'].lower()]
    candidates = canonical or [p for p in parameters if p.get('name') == expected['parameter_name']]
    parameter = candidates[0] if len(candidates) == 1 else None
    findings = []
    for rule in config['rules']:
        check = rule['check']
        target, actual, wanted, outcome = 'file', None, None, 'REVIEW'
        if check == 'parameter_exists':
            actual, wanted = bool(candidates), True
            if candidates:
                outcome = 'PASS' if parameter is not None else 'REVIEW'
            elif inventory.get('parameter_list_complete') and not inventory.get('issues'):
                outcome = 'FAIL'
        elif not candidates:
            outcome = 'NOT_APPLICABLE'
        elif parameter is not None:
            field = {'parameter_is_shared': 'is_shared', 'shared_guid_matches': 'shared_guid',
                     'data_type_matches': 'data_type', 'binding_matches': 'binding',
                     'family_ui_group_matches': 'family_ui_group'}.get(check)
            if field:
                wanted = {'is_shared': True, 'shared_guid': expected['shared_guid'].lower(),
                          'data_type': expected['data_type'], 'binding': expected['binding'],
                          'family_ui_group': expected['family_ui_group']}[field]
                actual = parameter.get(field)
                if check == 'shared_guid_matches' and parameter.get('is_shared') is False:
                    outcome = 'NOT_APPLICABLE'
                elif actual is not None:
                    outcome = 'PASS' if actual == wanted else 'FAIL'
            elif check == 'every_type_value_nonblank':
                if parameter.get('binding') != 'type' or parameter.get('data_type') != 'Text':
                    outcome = 'NOT_APPLICABLE'
                elif inventory['types']:
                    for family_type in inventory['types']:
                        matching = [v for v in inventory['values'] if v['type_key'] == family_type['type_key']
                                    and v['parameter_key'] == parameter['parameter_key']]
                        value = matching[0] if len(matching) == 1 else {}
                        status = value.get('value_status')
                        actual = value.get('value')
                        result = 'REVIEW'
                        if status == 'present' and actual is not None:
                            result = 'PASS' if actual.strip() else 'FAIL'
                        elif status == 'unset':
                            result = 'FAIL'
                        findings.append(_finding(rule, family_type['type_key'], result, 'nonblank', actual))
                    continue
        findings.append(_finding(rule, target, outcome, wanted, actual))
    return findings


def _finding(rule, target, result, expected, actual):
    return {'target_key': target, 'rule_id': rule['rule_id'], 'result': result,
            'severity': rule['severity'], 'expected': expected, 'actual': actual,
            'message': rule['failure_finding'] if result == 'FAIL' else result}


def compliance(findings):
    results = [f['result'] for f in findings]
    for status in ('ERROR', 'FAIL', 'REVIEW'):
        if status in results:
            return status
    return 'PASS' if 'PASS' in results else 'REVIEW'
