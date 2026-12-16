from pyrevit import DB, forms
from p07_catalog import catalog
from p07_files import ROOT
import os


def select(log):
    path = forms.pick_file(file_ext='csv', init_dir=os.path.join(ROOT, 'examples'),
                           title='Choose a Project 07 catalog')
    if not path:
        return None
    rows = catalog(path, log)
    for row in rows:
        if not DB.NamingUtils.IsValidName(row['type_name']):
            raise ValueError('Invalid Revit type name on line %d' % row['line'])
    lines = [u'{type_name}  {width_mm} x {height_mm} x {depth_mm}'.format(**r)
             for r in rows]
    return rows, u'Width x Height x Depth (mm)\n' + u'\n'.join(lines)


def preview(app, folder, log):
    selection = select(log)
    if not selection:
        return 'CANCELLED'
    forms.alert(selection[1])
    return 'CATALOG_CHECKED'


def trial_run(app, folder, log):
    from p07_generate import trial
    selection = select(log)
    if not selection:
        return 'CANCELLED'
    rows, summary = selection
    choice = forms.CommandSwitchWindow.show(
        ['Rollback after first type', 'Check all types'], message=summary + '\nNo RFA saved.')
    if not choice:
        return 'CANCELLED'
    return trial(app, folder, log, rows, choice.startswith('Rollback'))


def generate_output(app, folder, log):
    from p07_output import save
    selection = select(log)
    if not selection:
        return 'CANCELLED'
    rows, summary = selection
    if not forms.alert(summary + '\nGenerate a separate RFA?', yes=True, no=True, ok=False):
        return 'CANCELLED'
    return save(app, folder, log, rows)


def placement(app, folder, log):
    from pyrevit import revit
    from p07_files import OUTPUTS
    from p07_place import place
    uidoc = revit.uidoc
    doc = uidoc.Document
    view = uidoc.ActiveGraphicalView
    if view is None:
        raise ValueError('Open a graphical floor plan before placement')
    path = forms.pick_file(file_ext='rfa', init_dir=OUTPUTS,
                           title='Select the visually reviewed P07_Cabinet.rfa')
    if not path or not forms.alert(
            u'Load and place three cabinets in %s? Confirm this is a disposable '
            u'unsaved project and the output passed visual review.' % doc.Title,
            yes=True, no=True, ok=False):
        return 'CANCELLED'
    return place(doc, path, log, view=view)
