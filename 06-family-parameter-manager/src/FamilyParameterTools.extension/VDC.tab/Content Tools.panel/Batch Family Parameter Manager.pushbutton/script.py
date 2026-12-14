from __future__ import unicode_literals
import json
import os
from pyrevit import forms, revit
from p06.inputs import load
from p06.plan import preview
from p06.revit import Revit


def main():
    base = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..'))
    job = load(base)
    api = Revit(revit.doc.Application)
    plan = preview(job, api)
    print(json.dumps(job['config'], indent=2, sort_keys=True))
    for family in plan:
        print(json.dumps(family, indent=2, sort_keys=True))
    forms.alert('Preview only. Review the output window. No files saved.')


try:
    main()
except Exception as error:
    forms.alert('Stopped. Check open documents and shared parameter settings.\n' + str(error))
