from __future__ import unicode_literals
import json
import os
from pyrevit import forms, revit
from p06.inputs import load, require
from p06.batch import batch
from p06.plan import preview
from p06.revit import Revit


def main():
    base = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../../../..'))
    job = load(base)
    api = Revit(revit.doc.Application)
    plan = preview(job, api)
    dry = job['config']['execution']['dry_run']
    content = json.dumps(dict(configuration=job['config'], input_hashes=job['hashes'],
                              families=plan), sort_keys=True, indent=2, ensure_ascii=False)
    print(content)
    if dry:
        forms.alert('Dry run. Review the output window. No files saved.')
        return
    root = job['config']['inputs']['family_root'].lower()
    require(root == 'sample-models/02-working-families' or root.startswith('outputs/'),
            'Use disposable working families or verified outputs for execution')
    require(job['config']['execution']['output_root'].lower() == 'outputs',
            'Select the independent outputs folder')
    confirmed = review(content)
    with forms.ProgressBar(title='Family {value} of {max_value}', cancellable=True) as bar:
        def cancelled(index):
            bar.update_progress(index+1, len(plan))
            return bar.cancelled
        folder, results, totals = batch(api, job, plan, lambda: load(base),
                                        confirmed, cancelled)
    print(json.dumps(results, indent=2))
    forms.alert('Review changes.csv in ' + folder + '\n' + json.dumps(totals) +
                '\nFor SAFETY_STOP check open documents, transactions and shared settings before retrying.')


def review(content):
    import clr
    clr.AddReference('System.Windows.Forms')
    from System.Windows.Forms import (Form, Button, TextBox, DockStyle,
                                      DialogResult, ScrollBars)
    dialog = Form(Text='Review exact plan before execution', Width=900, Height=700)
    try:
        box = TextBox(Multiline=True, ReadOnly=True, ScrollBars=ScrollBars.Both,
                      WordWrap=False, Dock=DockStyle.Fill)
        box.Text = content.replace('\n','\r\n')
        dialog.Controls.Add(box)
        for label, result in [('Execute this plan', DialogResult.OK),
                              ('Cancel', DialogResult.Cancel)]:
            button = Button(Text=label, DialogResult=result, Dock=DockStyle.Bottom, Height=36)
            dialog.Controls.Add(button)
            if result == DialogResult.Cancel:
                dialog.CancelButton = button
        return dialog.ShowDialog() == DialogResult.OK
    finally:
        dialog.Dispose()


try:
    main()
except Exception as error:
    forms.alert('Stopped. Check open documents and shared parameter settings.\n' + str(error))
