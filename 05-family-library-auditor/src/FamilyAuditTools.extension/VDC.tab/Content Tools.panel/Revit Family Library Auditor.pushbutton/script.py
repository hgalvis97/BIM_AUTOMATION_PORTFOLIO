# -*- coding: utf-8 -*-
"""M01: validate a standards file and list family filenames without opening them."""

import os

from pyrevit import forms, script
from p05_family_audit.configuration import ConfigurationError
from p05_family_audit.discovery import DiscoveryError
from p05_family_audit.preflight import prepare_scan

__title__ = "Family Library\nAuditor"
__doc__ = "M01: validate JSON and discover RFA files. Does not open or audit families."
__author__ = "BIM Automation Portfolio"
__min_revit_ver__ = 2024

try:
    text_type = unicode
except NameError:
    text_type = str


def html_text(value):
    return (text_type(value).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;").replace("'", "&#39;"))


def project_root():
    current = os.path.dirname(os.path.abspath(__file__))
    for unused in range(5):
        current = os.path.dirname(current)
    return current


def main():
    root = project_root()
    try:
        result = prepare_scan(
            lambda: forms.pick_file(file_ext="json", init_dir=os.path.join(root, "config"),
                                    title="Select family standards JSON"),
            lambda: forms.pick_folder(title="Select a family folder (nonrecursive)",
                                      init_dir=os.path.join(root, "sample-models")))
    except (ConfigurationError, DiscoveryError) as error:
        forms.alert(text_type(error), title="Family Library Auditor - Preflight failed")
        return
    if result["status"] == "CANCELLED":
        return
    discovery = result["discovery"]
    output = script.get_output()
    output.print_html("<h2>Family Library Auditor - M01 discovery</h2>")
    output.print_html("<p>Standard: {0} ({1}); {2} validated checks.</p>".format(
        html_text(result["standards"]["standard_name"]),
        html_text(result["standards"]["standard_version"]),
        len(result["standards"]["rules"])))
    output.print_html("<p>Folder: {0}</p><p>RFA candidates: {1}; excluded backups: {2}.</p>".format(
        html_text(discovery["folder"]), len(discovery["files"]),
        len(discovery["excluded_backups"])))
    output.print_html("<p>Discovery only. No family was opened or audited. "
                      "An .rfa extension does not prove a valid Revit file.</p>")
    if not discovery["files"]:
        output.print_html("<p>No RFA candidates found in this folder.</p>")
    for record in discovery["files"]:
        output.print_html("<div>{0}</div>".format(html_text(record["file_name"])))
    if discovery["excluded_backups"]:
        output.print_html("<p>Excluded numbered backups:</p>")
        for name in discovery["excluded_backups"]:
            output.print_html("<div>{0}</div>".format(html_text(name)))


if __name__ == "__main__":
    main()
