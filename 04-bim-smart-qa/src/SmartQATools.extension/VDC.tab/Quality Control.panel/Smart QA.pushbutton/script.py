# -*- coding: utf-8 -*-
"""Discover host model categories and audit supported instances."""

from pyrevit import revit, forms, script
from System import DateTime, Guid
from System.Diagnostics import Stopwatch

# Resolve the extension-local package through pyRevit's extension lib path.
from smartqa.model_scanner import document_problem, scan_model
from smartqa.element_extractor import extract_categories
from smartqa.qa_rules import get_rules
from smartqa.rule_engine import run_audit
from smartqa.csv_exporter import write_findings


__title__ = "Smart QA"
__doc__ = "Inventory host categories and audit doors, windows, walls, floors and roofs."
__author__ = "BIM Automation Portfolio"
__min_revit_ver__ = 2024


def html_text(value):
    """Escape all model content before inserting it into output HTML."""
    return (unicode(value).replace(u"&", u"&amp;")
            .replace(u"<", u"&lt;").replace(u">", u"&gt;")
            .replace(u'"', u"&quot;").replace(u"'", u"&#39;"))


def print_table(output, headings, rows, element_link=None):
    """Keep model text out of Markdown and trusted markup."""
    header = "".join("<th>{}</th>".format(html_text(h)) for h in headings)
    body = "".join(
        "<tr>{}</tr>".format("".join(
            "<td>{}</td>".format(element_link(cell) if index == 1 and element_link else html_text(cell))
            for index, cell in enumerate(row)
        )) for row in rows
    )
    output.print_html("<table><thead><tr>{}</tr></thead><tbody>{}</tbody></table>"
                      .format(header, body))


class CategoryOption(object):
    """Keep stable category identity separate from the UI label."""

    def __init__(self, record):
        self.record = record
        self.name = "{} ({})".format(record["category_name"], record["count"])


def element_link(output, document, element_id):
    from pyrevit import DB, coreutils
    from System import Int64

    try:
        native_id = DB.ElementId(Int64(element_id))
        if document.GetElement(native_id) is not None:
            return coreutils.reverse_html(output.linkify(native_id))
    except Exception as error:
        script.get_logger().debug("Element link unavailable: %s", type(error).__name__)
    return html_text(element_id)


def offer_export(output, result):
    from System.IO import File

    incomplete = result['audit_status'] == 'INCOMPLETE'
    if incomplete and not result['findings']:
        return
    prompt = 'Save the findings as CSV?'
    if incomplete:
        prompt = 'This audit is incomplete. Export the available findings as an INCOMPLETE CSV?'
    elif not result['findings']:
        prompt = 'No findings were reported. Save a CSV containing only the column headers?'
    if not forms.alert(prompt, title='Smart QA - Export Findings', ok=False, yes=True, no=True):
        return
    default_name = DateTime.UtcNow.ToString("'BIM_QA_Findings_'yyyyMMdd_HHmmss'.csv'")
    while True:
        path = forms.save_file(files_filter='CSV files (*.csv)|*.csv', default_name=default_name,
                               title='Save Smart QA Findings')
        if not path:
            return
        if not path.lower().endswith('.csv'):
            path += '.csv'
        replace_existing = File.Exists(path)
        if replace_existing and not forms.alert('Replace the existing CSV?', title='Smart QA',
                                                ok=False, yes=True, no=True):
            continue
        try:
            count = write_findings(path, result, replace_existing=replace_existing)
        except Exception as error:
            script.get_logger().debug('CSV export failed: %s', type(error).__name__)
            if forms.alert('The CSV could not be saved. Choose another destination?',
                           title='Smart QA - Export Failed', ok=False, yes=True, no=True):
                continue
            return
        output.print_md('**CSV saved.** {} findings exported.'.format(count))
        forms.alert('CSV saved. {} findings exported.'.format(count), title='Smart QA', warn_icon=False)
        return


def audit_selected(document, selected_rows, inventory, output, discovery_seconds):
    scope = ", ".join("{} ({})".format(row["category_name"], row["count"])
                      for row in selected_rows)
    if not forms.alert(
            "Audit scope: {}\nHost project only. Rules vary by category.\n"
            "Door and window Marks: duplicates checked within each category, ignoring "
            "case and surrounding whitespace.\nRead-only audit.\nRun audit?".format(scope),
            title="Smart QA - Confirm Audit Scope", ok=False, yes=True, no=True):
        output.print_md("**Audit cancelled before extraction.**")
        return
    audit_timer = Stopwatch.StartNew()
    with forms.ProgressBar(title="Reading selected category parameters...",
                           cancellable=True, indeterminate=True, step=10) as progress:
        def extraction_progress(processed):
            progress.update_progress(processed, max(processed, 1))
            return not progress.cancelled
        batch = extract_categories(document, selected_rows, extraction_progress)
    extraction_seconds = audit_timer.Elapsed.TotalSeconds
    if batch["cancelled"]:
        output.print_md("## Audit Cancelled")
        output.print_md("Extraction stopped. No normal audit result or CSV was produced.")
        return
    context = {"selected_categories": selected_rows, "inventory": inventory,
               "category_complete": batch["category_complete"],
               "technical_issues": batch["technical_issues"],
               "audit_id": str(Guid.NewGuid()),
               "audit_timestamp_utc": DateTime.UtcNow.ToString("yyyy-MM-dd'T'HH:mm:ss'Z'"),
               "model_name": unicode(document.Title)}
    with forms.ProgressBar(title="Evaluating QA rules: {value}/{max_value}",
                           cancellable=True, step=1) as progress:
        def evaluation_progress(processed, total):
            if processed % 10 == 0 or processed == total:
                progress.update_progress(processed, max(total, 1))
            return not progress.cancelled
        result = run_audit(batch["records"], get_rules(), context, evaluation_progress)
        progress.update_progress(result["metrics"]["executed"], max(result["metrics"]["planned"], 1))
        evaluation_cancelled = progress.cancelled
    if result["audit_status"] == "CANCELLED" or evaluation_cancelled:
        output.print_md("## Audit Cancelled")
        output.print_md("Rule evaluation stopped. No normal audit result or CSV was produced.")
        return
    metrics = result["metrics"]
    output.print_md("## Audit Results")
    output.print_md("**Processing time:** {:.2f} s discovery | {:.2f} s extraction | {:.2f} s rules.".format(
        discovery_seconds, extraction_seconds, audit_timer.Elapsed.TotalSeconds - extraction_seconds))
    print_table(output, ["Audit ID", "UTC", "Status", "Rule set"], [[
        result["audit_id"], result["audit_timestamp_utc"], result["audit_status"], result["rule_set_version"]]])
    print_table(output, ["Metric", "Count"], [
        ["Scoped instances", metrics["scoped_elements"]],
        ["Extracted instances", metrics["extracted_elements"]],
        ["Unprocessed instances", metrics["unprocessed_elements"]],
        ["Affected instances", metrics["affected_elements"]],
        ["Findings", len(result["findings"])],
        ["Planned evaluations", metrics["planned"]],
        ["Executed evaluations", metrics["executed"]],
        ["Pending evaluations", metrics["pending"]],
    ] + [[state, metrics["evaluation_counts"][state]]
         for state in ("PASS", "FAIL", "NOT_EVALUATED", "SKIPPED")]
      + [[severity, metrics["severity_counts"][severity]] for severity in ("ERROR", "WARNING", "REVIEW")])
    if result["audit_status"] == "INCOMPLETE":
        output.print_md("### Incomplete audit")
        output.print_md("The extracted scope differs from discovery or a category could not be fully read.")
    print_table(output, ["Selected category", "Discovered", "Extracted", "Extraction status"], [
        [row["category_name"], row["count"], batch["actual_counts"].get(row["category_key"], 0),
         "Complete" if batch["category_complete"].get(row["category_key"]) else "Incomplete"]
        for row in selected_rows
    ])
    output.print_md("### Findings")
    output.print_md("Use the Element ID link to select an element or the adjacent icon to show it. "
                    "Keep the audited model active in Revit.")
    print_table(output, ["Category", "Element ID", "Rule ID", "Parameter", "Current Value", "Unit",
                         "Read State", "Status", "Severity", "Expected Condition", "Description"], [
        [f["category_name"], f["element_id"], f["rule_id"], f["parameter"],
         f["current_value"] if f["current_value"] is not None else "", f["unit"],
         f["read_state"], f["status"], f["severity"], f["expected_condition"], f["description"]]
        for f in result["findings"][:500]
    ], element_link=lambda value: element_link(output, document, value))
    if len(result["findings"]) > 500:
        output.print_md("Showing first 500 of {} findings. CSV export includes all findings.".format(len(result["findings"])))
    if not result["findings"]:
        output.print_md("No findings for evaluated rules. Check coverage and execution status.")
    output.print_md("### Extracted Values")
    def display_value(read):
        if read is None:
            return ""
        return "{} [{} / {}]".format(
            read["value"] if read["value"] is not None else "", read["state"], read["source"])
    fields = [("Mark", "Mark"), ("Width", "Width (mm)"), ("Height", "Height (mm)"),
              ("Length", "Length (mm)"), ("Area", "Area (m2)")]
    active_fields = [(key, label) for key, label in fields
                     if any(key in record["parameters"] for record in batch["records"])]
    print_table(output, ["Category", "Element ID", "Type ID", "Type"] + [label for key, label in active_fields], [
        [r["category_name"], r["element_id"], r["type_id"], r["type_name"],
         ] + [display_value(r["parameters"].get(key)) for key, label in active_fields]
        for r in batch["records"][:500]
    ])
    if len(batch["records"]) > 500:
        output.print_md("Showing first 500 of {} extracted instances.".format(len(batch["records"])))
    if metrics["evaluation_counts"]["NOT_EVALUATED"] or metrics["pending"]:
        output.print_md("**Coverage is partial or indeterminate. Unavailable checks are not PASS.**")
    if result["technical_issues"]:
        output.print_md("### Technical Issues")
        output.print_md("Total technical issues: {} (showing up to 20).".format(len(result["technical_issues"])))
        print_table(output, ["Issue"], [[issue] for issue in result["technical_issues"][:20]])
    offer_export(output, result)


def main():
    """Run discovery in the current command context without editing the model."""
    document = revit.doc
    problem = document_problem(document)
    if problem:
        forms.alert(problem, title="Smart QA")
        return

    output = script.get_output()
    output.set_title("BIM Smart QA - Audit Report")
    discovery_timer = Stopwatch.StartNew()
    with forms.ProgressBar(title="Discovering host model categories...",
                           cancellable=True, indeterminate=True) as progress:
        def update_progress(processed):
            progress.update_progress(processed, max(processed, 1))
            return not progress.cancelled

        result = scan_model(document, update_progress)
    discovery_seconds = discovery_timer.Elapsed.TotalSeconds

    if result["status"] == "CANCELLED":
        output.print_md("## Discovery Cancelled")
        output.print_md("No category selection, audit or CSV was produced.")
        return

    output.print_md("# BIM Smart QA - Model Discovery")
    output.print_html("<p><b>Model:</b> {}</p>".format(html_text(document.Title)))
    output.print_md(
        "**Scope:** Host project model instances; no view, phase, level or "
        "design-option filter. Group members are included when accessible; "
        "group/assembly containers, links, imports, types, annotations and "
        "known internal/datum objects are excluded. Counts follow this scope."
    )
    output.print_md("## Model Category Inventory")
    print_table(output, ["Category", "Category ID", "Instances", "Audit Support"], [
        [row["category_name"], row["category_key"], row["count"],
         "Supported" if row["supported"] else "Inventory only"]
        for row in result["inventory"]
    ])
    output.print_md(
        "**Processed collector instances:** {} | **Excluded:** {} | "
        "**Discovery errors:** {}".format(
            result["processed_count"], result["excluded_count"], result["error_count"])
    )
    if result["status"] != "COMPLETED":
        output.print_md("## Discovery Incomplete")
        output.print_md("Counts may be partial. Category selection is disabled. "
                        "No audit has run. Diagnostic samples (up to 20):")
        print_table(output, ["Technical issue"], [
            [issue] for issue in result["technical_issues"]
        ])
        forms.alert("Discovery incomplete. Review the output before retrying.",
                    title="Smart QA")
        return

    choices = [CategoryOption(row) for row in result["inventory"] if row["supported"]]
    if not choices:
        output.print_md("**No supported categories found.** No audit has run.")
        forms.alert("No auditable categories found. Supported categories: "
                    "Doors, Windows, Walls, Floors and Roofs.", title="Smart QA")
        return

    output.print_md("**Audit rules:** Doors and Windows: Mark, type and dimensions. "
                    "Walls: type and length. Floors and Roofs: type and area.")
    selected = forms.SelectFromList.show(
        choices, name_attr="name", multiselect=True,
        title="Select categories to audit",
        button_name="Confirm Categories", width=520, height=400,
    )
    if not selected:
        output.print_md("**Selection cancelled or empty.** No audit has run.")
        return

    output.print_md("## Selected Categories")
    print_table(output, ["Category", "Category ID", "Instances"], [
        [option.record["category_name"], option.record["category_key"],
         option.record["count"]] for option in selected
    ])
    output.print_md("**Selected instances:** {}".format(
        sum(option.record["count"] for option in selected)))
    audit_selected(document, [option.record for option in selected], result["inventory"], output,
                   discovery_seconds)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        script.get_logger().exception("Smart QA execution failed.")
        forms.alert("Smart QA failed. No complete audit result was produced. "
                    "Review the diagnostic output before retrying.", title="Smart QA")
