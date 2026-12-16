"""Local M02 test only. Inject failure after ADD; never save a family."""
from __future__ import unicode_literals, print_function
import io
import json
import os
import shutil
import sys
import uuid

__title__ = 'M02 Rollback\nTEST ONLY'
__doc__ = ('Test only: add a shared parameter to a disposable copy, inject an '
           'exception and verify rollback. No family is saved.')


class InjectedFailure(Exception):
    """Expected test failure after a verified in-memory parameter addition."""


def main():
    from pyrevit import forms, revit
    # Locate the project from either the dormant tests folder or a temporary button.
    base = os.path.abspath(os.path.dirname(__file__))
    while not (os.path.isfile(os.path.join(base, 'config', 'change_rules.json')) and
               os.path.isfile(os.path.join(base, 'tests', 'fixture_manifest.csv'))):
        parent = os.path.dirname(base)
        if parent == base:
            raise ValueError('Cannot locate Project 06 root.')
        base = parent
    lib = os.path.join(base, 'src', 'FamilyParameterTools.extension', 'lib')
    if lib not in sys.path:
        sys.path.insert(0, lib)
    from p06.inputs import digest, rows, safe, require, text
    from p06.revit import Revit, matching
    from p06.writer import modify

    confirmed = forms.alert(
        'M02 TEST ONLY\n\nA fresh disposable Window copy will be opened.\n'
        'The parameter will be added, then a test exception will force rollback.\n'
        'No family will be saved. Continue?',
        title='M02 rollback check', yes=True, no=True)
    if not confirmed:
        return
    require(revit.doc is not None, 'Open a practice project before this check.')
    app = revit.doc.Application
    selection_before = app.SharedParametersFilename
    table = rows(safe(base, 'tests/fixture_manifest.csv'))
    header = next(table)
    fixtures = [dict(zip(header, row)) for row in table]
    require(len(fixtures) == 13, 'Expected 13 manifest resources.')
    for fixture in fixtures:
        require(digest(safe(base, fixture['relative_path'])) ==
                fixture['copy_sha256'], 'A preserved fixture differs from baseline.')
    baseline = [f for f in fixtures if f['fixture_id'] == 'P06-F02']
    require(len(baseline) == 1, 'Expected one controlled Window baseline.')
    definition = safe(base, 'config/shared_parameters.txt')
    source = safe(base, baseline[0]['relative_path'])
    folder = safe(base, 'outputs/m02-rollback/' + text(uuid.uuid4()))
    os.makedirs(folder)
    working = os.path.join(folder, 'Window-Fixed.rfa')
    shutil.copyfile(source, working)
    require(digest(working) == baseline[0]['copy_sha256'], 'Disposable copy mismatch.')
    report = dict(
        test='M02_POST_ADD_ROLLBACK', status='NOT_COMPLETED',
        source_fixture_id='P06-F02',
        working_relative_path=os.path.relpath(working, base).replace('\\', '/'),
        source_hash_before=baseline[0]['copy_sha256'],
        working_hash_before=digest(working),
        parameter_absent_before=False, parameter_added_before_failure=False,
        expected_failure_observed=False, parameter_absent_after_rollback=False,
        snapshot_restored=False, transaction='NOT_STARTED',
        transaction_status_after='NOT_READ', close='NOT_OPENED',
        shared_selection_restored=False, save_calls=0, assign_calls=0,
        fixture_hashes_after=[], fixture_preservation='NOT_CHECKED')

    class RollbackAPI(Revit):
        def __init__(self, application):
            Revit.__init__(self, application)
            self.test_transaction = None

        def transaction(self, doc):
            self.test_transaction = Revit.transaction(self, doc)
            return self.test_transaction

        def add(self, doc):
            Revit.add(self, doc)
            report['parameter_added_before_failure'] = (
                len(matching(doc.FamilyManager)) == 1)
            require(report['parameter_added_before_failure'],
                    'Parameter was not added before injection.')
            raise InjectedFailure('Expected M02 failure after ADD.')

        def assign(self, doc, assignments):
            report['assign_calls'] += 1
            raise AssertionError('This test must never assign values.')

        def save(self, doc, destination):
            report['save_calls'] += 1
            raise AssertionError('This test must never save a family.')

    api = RollbackAPI(app)
    try:
        with api.open(working) as doc:
            report['close'] = 'OPENED'
            snapshot = api.inspect(doc)
            report['parameter_absent_before'] = not matching(doc.FamilyManager)
            require(report['parameter_absent_before'], 'Test input already has parameter.')
            try:
                modify(api, doc, definition,
                       [dict(operation='ADD', type_name='', old_status='N/A')],
                       report)
            except InjectedFailure:
                report['expected_failure_observed'] = True
            finally:
                tx = api.test_transaction
                if tx is not None:
                    status = str(tx.GetStatus())
                    report['transaction_status_after'] = status
                    # Never dispose an active/uncertain transaction as proof of rollback.
                    if status in ('RolledBack', 'Committed', 'Uninitialized'):
                        tx.Dispose()
            require(report['expected_failure_observed'], 'Expected injection did not occur.')
            require(report['transaction'] == 'RolledBack' and
                    report['transaction_status_after'] == 'RolledBack',
                    'Transaction rollback was not confirmed.')
            report['parameter_absent_after_rollback'] = not matching(doc.FamilyManager)
            report['snapshot_restored'] = api.inspect(doc) == snapshot
            require(report['parameter_absent_after_rollback'] and
                    report['snapshot_restored'], 'In-memory state was not restored.')
            report['shared_selection_restored'] = (
                app.SharedParametersFilename == selection_before)
            require(report['shared_selection_restored'],
                    'Shared Parameter selection was not restored.')
        report['close'] = 'CLOSED_WITHOUT_SAVE'
        report['status'] = 'PASS'
    except Exception as error:
        report['status'] = 'FAIL'
        report['error_type'] = type(error).__name__
        print('M02 rollback check failed: ' + text(error))
    finally:
        try:
            report['working_hash_after'] = digest(working)
            report['working_preserved'] = (
                report['working_hash_after'] == report['working_hash_before'])
            report['shared_selection_restored'] = (
                app.SharedParametersFilename == selection_before)
            for fixture in fixtures:
                actual = digest(safe(base, fixture['relative_path']))
                report['fixture_hashes_after'].append(dict(
                    fixture_id=fixture['fixture_id'], sha256=actual,
                    matches_baseline=actual == fixture['copy_sha256']))
            report['fixture_preservation'] = (
                'MATCH' if all(f['matches_baseline']
                               for f in report['fixture_hashes_after']) else 'MISMATCH')
            if (not report['working_preserved'] or
                    not report['shared_selection_restored'] or
                    report['fixture_preservation'] != 'MATCH' or
                    report['save_calls'] or report['assign_calls']):
                report['status'] = 'FAIL'
        except Exception as error:
            report['status'] = 'FAIL'
            report['final_check_error_type'] = type(error).__name__
        result_path = os.path.join(folder, 'rollback-check.json')
        with io.open(result_path, 'w', encoding='utf8') as handle:
            handle.write(text(json.dumps(report, indent=2, sort_keys=True,
                                         ensure_ascii=False)))
        print(json.dumps(report, indent=2, sort_keys=True, ensure_ascii=False))
        print('Report: ' + result_path)
    forms.alert(
        ('PASS: parameter added, expected failure, RolledBack, parameter absent.\n'
         'Closed without save; hashes unchanged; shared selection restored.\n'
         if report['status'] == 'PASS' else
         'FAIL: stop and inspect open documents, transaction state and shared settings.\n')
        + 'Review rollback-check.json in:\n' + folder,
        title='M02 rollback check')


try:
    main()
except Exception as error:
    from pyrevit import forms
    forms.alert('Rollback check stopped: ' + str(error) +
                '\nInspect open documents and shared settings before retrying.',
                title='M02 rollback check')
