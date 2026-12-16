"""Synthetic audit contract data only."""
import hashlib
import unittest
import uuid
from p06.audit import compare, index


def synthetic(result, revision):
    run = str(uuid.uuid4())
    key = hashlib.sha256(b'synthetic\nx.rfa').hexdigest()
    manifest = dict(audit_run_id=run, library_id='synthetic', standard_id='example',
                    standard_version='1', schema_version='1.0.0')
    family = dict(file_id=key, relative_path='X.rfa', audit_run_id=run,
                  library_id='synthetic', content_hash=revision,scan_status='COMPLETED')
    finding = dict(file_id=key, audit_run_id=run, target_key='type:Synthetic',
                   rule_id='example', result=result, expected='synthetic')
    return index(manifest,[family],[finding])


class Audit(unittest.TestCase):
    def test_lineage(self):
        a,b = synthetic('FAIL','a'*64), synthetic('PASS','b'*64)
        change = dict(relative_path='X.rfa',output_relative_path='X.rfa',
                      source_hash='a'*64, output_hash='b'*64,status='COMMITTED_SAVED_VERIFIED')
        def outcome():
            return compare(a,b,[change],['example'])[0]['outcome']
        self.assertEqual(outcome(),'FIXED')
        change['output_hash']='c'*64
        self.assertEqual(outcome(),'UNRESOLVED')
        change['status']='CONFLICT'
        self.assertEqual(outcome(),'OPEN_CONFLICT')
        b[0]['standard_version']='2'
        with self.assertRaises(ValueError):
            outcome()
