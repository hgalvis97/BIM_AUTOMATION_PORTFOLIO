"""Offline development runner. Run from Project 08."""
import sys
import uuid

sys.path.insert(0, 'src/TemplateAuditTools.extension/lib')
from p08_report import audit, token

if __name__ == '__main__':
    run = str(uuid.uuid4())
    for case in ('reference', 'target'):
        path = 'tests/fixtures/synthetic_%s_inventory.json' % case
        report = audit('config/template_standard.json', path,
                       'outputs/' + run + '/' + case, run)
        print(token(report))
        if report['counts']['ERROR']:
            sys.exit(1)
