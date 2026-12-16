"""Audit only the active project. Cancel any prompt to exit before extraction."""
from __future__ import unicode_literals
import os
import uuid

from pyrevit import DB, forms, revit
from p08_active import capture
from p08_report import audit, token


def main():
    config = forms.pick_file(file_ext='json', title='Choose a verified Revit standard')
    if not config:
        return
    label = forms.ask_for_string(prompt='Document label (no paths or element IDs)')
    if not label:
        return
    parent = forms.pick_folder(title='Choose a report folder')
    if not parent:
        return
    run = str(uuid.uuid4())
    output = os.path.join(parent, 'p08-' + run)
    result = audit(config, lambda: capture(DB, revit.doc, label),
                   output, run, live=True, label=label)
    forms.alert('Extraction: {0}\n{1}\nEvaluated: {2}\nCompliance: {3}\n{4}'.format(
        result.get('extraction_status', 'invalid'), token(result['counts']),
        result['denominator'], token(result['compliance']), output),
        title='Revit Template Standards Auditor')


try:
    main()
except Exception as exc:
    forms.alert('Audit failed. Discard incomplete reports.\n{0}'.format(exc))
