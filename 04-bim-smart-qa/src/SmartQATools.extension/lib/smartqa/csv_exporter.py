# -*- coding: utf-8 -*-
"""Write Smart QA findings as UTF-8 CSV with a stable schema."""

from System import Guid
from System.IO import File, FileAccess, FileMode, FileShare, FileStream, Path, StreamWriter
from System.Text import UTF8Encoding


HEADERS = (
    "AuditId", "AuditTimestampUtc", "AuditStatus", "SchemaVersion", "RuleSetVersion",
    "ProfileName", "ModelName", "Scope", "Category", "CategoryId", "ElementId",
    "UniqueId", "Family", "Type", "TypeId", "RuleId", "Parameter", "ParameterSource",
    "ReadState", "CurrentValue", "Unit", "ExpectedCondition", "Issue", "Severity",
    "Status", "Description", "RelatedElementIds",
)


def csv_cell(value):
    if value is None:
        return u''
    if isinstance(value, float):
        return u'{:.17g}'.format(value)
    if isinstance(value, (int, long)):
        return unicode(value)
    text = unicode(value)
    if text.startswith((u'\t', u'\r', u'\n')) or text.lstrip().startswith((u'=', u'+', u'-', u'@')):
        text = u"'" + text
    return u'"' + text.replace(u'"', u'""') + u'"'


def finding_row(result, finding):
    element = finding['record']
    value = finding['current_value']
    if value is not None and finding['unit']:
        value = float(value)
    return (
        result['audit_id'], result['audit_timestamp_utc'], result['audit_status'], '1.0',
        result['rule_set_version'], result['profile_name'], result['model_name'], result['scope'],
        finding['category_name'], long(finding['category_key']), long(finding['element_id']),
        element['unique_id'], element['family'], element['type_name'],
        long(element['type_id']) if element['type_id'] is not None else None,
        finding['rule_id'], finding['parameter'], finding['parameter_source'], finding['read_state'],
        value, finding['unit'], finding['expected_condition'], finding['issue'],
        finding['severity'], finding['status'], finding['description'],
        u';'.join(unicode(long(value)) for value in finding['related_element_ids']),
    )


def write_findings(path, result, replace_existing=False):
    """Publish a completed temporary file. Failed writes preserve the destination."""
    if result['audit_status'] not in ('COMPLETED', 'INCOMPLETE'):
        raise ValueError('Only completed or incomplete audits can be exported.')
    findings = result['findings']
    if result['audit_status'] == 'INCOMPLETE' and not findings:
        raise ValueError('An incomplete audit without findings cannot be exported.')
    path = Path.GetFullPath(path)
    temporary = Path.Combine(Path.GetDirectoryName(path), '.smart-qa-' + str(Guid.NewGuid()) + '.tmp')
    stream = FileStream(temporary, FileMode.CreateNew, FileAccess.Write, getattr(FileShare, 'None'))
    try:
        try:
            writer = StreamWriter(stream, UTF8Encoding(True, True))
            try:
                writer.NewLine = '\r\n'
                writer.WriteLine(','.join(HEADERS))
                for finding in findings:
                    writer.WriteLine(u','.join(csv_cell(value) for value in finding_row(result, finding)))
            finally:
                writer.Dispose()
        finally:
            stream.Dispose()
        if replace_existing:
            File.Replace(temporary, path, None)
        else:
            File.Move(temporary, path)
    finally:
        if File.Exists(temporary):
            File.Delete(temporary)
    return len(findings)
