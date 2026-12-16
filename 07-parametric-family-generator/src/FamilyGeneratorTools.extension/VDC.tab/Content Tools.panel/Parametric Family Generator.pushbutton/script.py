from pyrevit import forms, revit
from p07_files import execute
from p07_seed import preflight
from p07_ui import generate_output, placement, preview, trial_run


def main():
    app = revit.doc.Application
    actions = {'Inspect seed': preflight, 'Preview CSV': preview,
               "Trial on copy": trial_run, "Generate RFA": generate_output,
               "Load and place sample": placement}
    choice = forms.CommandSwitchWindow.show(sorted(actions), message='Project 07')
    if not choice:
        return
    folder, log = execute(app, choice, lambda path, record: actions[choice](app, path, record))
    forms.alert(u'%s\n%s\n%s' % (log['status'], log.get('error', '') or
                                 log.get('integrity_error', ''), folder))


if __name__ == '__main__':
    main()
