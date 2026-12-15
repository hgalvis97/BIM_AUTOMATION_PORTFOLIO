# -*- coding: utf-8 -*-
"""Discover, inspect or audit Revit families and export read-only audit results."""

import os

from pyrevit import forms, script
from p05_family_audit.configuration import ConfigurationError
from p05_family_audit.discovery import DiscoveryError
from p05_family_audit.preflight import prepare_scan

__title__ = "Family Library\nAuditor"
__doc__ = "Read-only family inventory, standards evaluation and CSV/JSON export."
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
    mode = forms.CommandSwitchWindow.show(
        ["Discover files (M01)", "Inspect families (M02)", "Audit and export (M03-M05)"],
        message="Choose a workflow. M02 opens compatible closed families without saving.")
    if not mode:
        return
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
    if mode == "Discover files (M01)":
        output.print_html("<p>Discovery only. No family was opened or audited. "
                          "An .rfa extension does not prove a valid Revit file.</p>")
    elif mode == "Inspect families (M02)":
        output.print_html("<p>Discovery preflight complete. M02 lifecycle results follow below; "
                          "no parameter audit is performed.</p>")
    elif mode == "Audit and export (M03-M05)":
        output.print_html("<p>Discovery preflight complete. Audit and export selected.</p>")
    if not discovery["files"]:
        output.print_html("<p>No RFA candidates found in this folder.</p>")
    for record in discovery["files"]:
        output.print_html("<div>{0}</div>".format(html_text(record["file_name"])))
    if discovery["excluded_backups"]:
        output.print_html("<p>Excluded numbered backups:</p>")
        for name in discovery["excluded_backups"]:
            output.print_html("<div>{0}</div>".format(html_text(name)))
    if mode == "Audit and export (M03-M05)":
        audit_discovery(discovery, result["standards"], output, root)
    if mode == "Inspect families (M02)" and discovery["files"]:
        inspect_discovery(discovery, output)


def inspect_discovery(discovery, output):
    from pyrevit import DB, HOST_APP
    from p05_family_audit.family_reader import inspect_family
    from p05_family_audit.revit_access import RevitFamilyAccess

    try:
        access = RevitFamilyAccess(HOST_APP.app, DB)
        documents_before = len(access.open_documents())
    except Exception as error:
        forms.alert(text_type(error), title="Family Library Auditor - M02 unavailable")
        return
    output.print_html("<h2>M02 - family document lifecycle</h2>")
    output.print_html("<p>No parameter compliance results or exports are produced. "
                      "Only confirmed current-version files may be opened.</p>")
    stop = False
    for record in discovery["files"]:
        if stop:
            output.print_html("<p>{0}: CANCELLED - previous safety failure stopped inspection.</p>"
                              .format(html_text(record["file_name"])))
            continue
        result = inspect_family(record["path"], access)
        stop = result["stop_required"]
        output.print_html("<h3>{0}</h3><p>Status: {1}; code: {2}; phase: {3}.</p>".format(
            html_text(result["file_name"]), html_text(result["scan_status"]),
            html_text(result["error_code"] or "NONE"), html_text(result["phase"])))
        output.print_html("<p>Family display: {0}; name source: {1}; name status: {2}.</p>".format(
            html_text(result["display_family_name"] or "(unavailable)"),
            html_text(result["family_name_source"]), html_text(result["family_name_status"])))
        output.print_html("<p>OwnerFamily.Name: {0}; document title: {1}.</p>".format(
            html_text(result["internal_family_name"] or "(not provided)"),
            html_text(result["document_title"] or "(not provided)")))
        output.print_html("<p>Category: {0}; key: {1}; category status: {2}.</p>".format(
            html_text(result["category_name"]),
            html_text(result["category_key"]), html_text(result["category_status"])))
        output.print_html("<p>File format: {0}; close: {1}; source: {2}; "
                          "read error: {3}; close error: {4}; exception: {5}.</p>".format(
            html_text(result["file_format"]), html_text(result["close_status"]),
            html_text(result["preservation"]), html_text(result["read_error"] or "NONE"),
            html_text(result["close_error"] or "NONE"), html_text(result["error_type"] or "NONE")))
        if stop:
            output.print_html("<p>Inspection stopped after a safety failure. Review open documents "
                              "and source files manually before retrying.</p>")
    try:
        documents_after = len(access.open_documents())
        output.print_html("<p>Application document count before: {0}; after: {1}. "
                          "Counts are diagnostic; they do not identify document ownership.</p>".format(
            documents_before, documents_after))
        if documents_before != documents_after:
            output.print_html("<p>Document count changed. Review open documents manually.</p>")
    except Exception as error:
        output.print_html("<p>Could not verify the final document count: {0}.</p>".format(
            html_text(type(error).__name__)))


def audit_discovery(discovery, standards, output, root):
    from pyrevit import DB, HOST_APP
    from p05_family_audit.revit_access import RevitFamilyAccess
    from p05_family_audit.inventory import read_inventory
    from p05_family_audit.batch import audit
    from p05_family_audit.exports import export_run
    library_id = forms.ask_for_string(prompt="Stable logical library ID (reuse for this library)",
                                      title="Family Library Auditor")
    if not library_id or not library_id.strip():
        return
    try:
        access = RevitFamilyAccess(HOST_APP.app, DB)
        with forms.ProgressBar(title="Family audit (cancel between files)", cancellable=True) as progress:
            completed = [0]
            def cancelled():
                progress.update_progress(completed[0], len(discovery["files"]))
                completed[0] += 1
                return progress.cancelled
            run = audit(discovery["files"], library_id, standards, access,
                        lambda doc: read_inventory(doc, DB), cancelled)
        output.print_html("<h2>Family Library Audit</h2>")
        output.print_html("<p>Inspection totals: {0}</p>".format(html_text(run["counts"])))
        for family in run["families"]:
            output.print_html("<h3>{0}</h3><p>Inspection: {1}; compliance: {2}; close: {3}; source: {4}</p>".format(
                html_text(family["relative_path"]), html_text(family["scan_status"]),
                html_text(family["compliance_status"]), html_text(family.get("close_status", "NOT_OPENED")),
                html_text(family.get("preservation", "NOT_CHECKED"))))
            for finding in family["findings"]:
                output.print_html("<div>{0}: {1}; {2}; {3}</div>".format(
                    html_text(finding["target_key"]), html_text(finding["rule_id"]),
                    html_text(finding["result"]), html_text(finding["message"])))
        destination = export_run(run, os.path.join(root, "outputs"))
        output.print_html("<p>CSV and JSON exports: {0}</p>".format(html_text(destination)))
    except Exception as error:
        forms.alert("Audit/export failed: " + type(error).__name__, title="Family Library Auditor")


if __name__ == "__main__":
    main()
