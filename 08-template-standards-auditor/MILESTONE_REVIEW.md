# Project 08 milestone review

Cloud baseline 19401189deadafd32e71524214fae74261042adb, plan v5, contract 1.0.
The M00 documents and synthetic oracle remain preparation records. This review records
subsequent work. No schema migration. No publishing or live execution.

## Reproduce Cloud checks

From 08-template-standards-auditor on CPython 3.12.14, Linux, 2026-12-14, at 81f7784:

```sh
python3 -m unittest discover -s tests
python3 tests/run_synthetic.py
python3 tests/check_runtime.py /tmp/grammar27
```

20 tests passed, including simulated API objects. The checker passed 7 runtime files.
It uses Python 3.12's deprecated lib2to3 parser generator with the
[2.7.18 grammar](https://raw.githubusercontent.com/python/cpython/v2.7.18/Grammar/Grammar)
saved at the supplied path (SHA-256 0f5f518adf3f43a7823c8d2f35305191e0af6c1686b4d1e898c1fbcf63e6f8eb).
On Windows use py -3.12 and supply the downloaded grammar path. The checker also
checks imports and flags selected write calls. It cannot verify IronPython library
behavior, .NET overloads, UI wiring or actual read-only behavior.

For incremental study, use git worktree add --detach ../review08 <sha> from the
repository root. Run discovery in that worktree's Project 08 directory. Keep only one
extension copy registered. Runtime modules below live under src/TemplateAuditTools.extension/lib.

## M01 · 1f6e2b2 · PURE_TESTED

Study p08_contract.py and tests/test_contract.py. Follow object_pairs_hook from bytes
through exact field checks, derived keys and completeness. Duplicate JSON names would
otherwise disappear before validation. Reproduce four tests at this commit. Try a duplicate
key and boolean scale in temporary copies. Expect ValueError before comparison. Capture
the test log and validation message. Verify UTF-8 decoding and duplicate member detection
again on the installed IronPython engine.

## M02 · 759234c · PURE_TESTED

Study p08_compare.py, p08_report.py, tests/test_compare.py and tests/run_synthetic.py.
Trace the union of stable keys, suppression of subordinate fields, and deterministic sort.
An incomplete collection cannot prove absence. An explicit retained filter with
rule_status=error scopes its diagnostic to the rule. Other keyed failures invalidate
presence. The reader omits components on other property failures. Collection-wide failure
invalidates all judgments in that collection. Invalid inputs produce a document ERROR.

11 tests at this commit. The exported CSV matched every identity and result in all 37
oracle rows. Repeated exports with identical run ID were byte-identical.

| Synthetic fixture | PASS | MISSING | MISMATCH | EXTRA | NOT_EVALUATED | ERROR | Compliance |
|---|---:|---:|---:|---:|---:|---:|---:|
| Reference | 19 | 0 | 0 | 0 | 0 | 0 | 19/19 |
| Target | 11 | 1 | 4 | 1 | 1 | 0 | 11/16 |

Inspect the missing construction plan, changed scale, door categories, wall rule,
extra plan, binding and removed category. Capture both summaries and decoded CSV diff.
Read CSV as UTF-8 with BOM, parse CSV first and JSON-decode each data cell. Text tokens
retain their quotes in Excel. A null denominator result means no evaluated requirements.
Compare rates only for equivalent coverage. See docs/data-contract.md for columns.

## M03 · 7aee06b · STATIC_CHECKED · R01–R04 NOT_RUN

Study p08_views.py and tests/test_views.py (13 cumulative tests). API member review
used the RevitAPI.xml documentation in Revit_All_Main_Versions_API_x64 2024.0.0.
FilteredElementCollector.OfClass(View) narrows to IsTemplate and the two supported
ViewType values. GetTemplateParameterIds minus GetNonControlledTemplateParameterIds
must include VIEW_DETAIL_LEVEL and, for plans, VIEW_SCALE. Verify those IDs in 2024.3,
including whether the UI exposes a scale pulldown instead. Read Scale and DetailLevel
only when controlled. Capture Include settings and compare each inventory value.
Disable Include in a disposable copy and expect keyed NOT_EVALUATED presence.

ParameterFilterElement.GetCategories resolves via Category.GetCategory and BuiltInCategory.
GetElementFilter must yield a direct non-inverted ElementParameterFilter with one
GetRules entry, FilterStringRule on built-in instance comments and FilterStringEquals.
Check GetRuleParameter, GetEvaluator, RuleString and case behavior against UI screenshots.
The XML documents case-insensitive evaluation. Literal configuration comparison preserves
case. Compound, wrapped and inverted filters remain unsupported. Capture actual wrapper
types and independent category findings before considering any normalization changes.

## M04 · 92a92dc · STATIC_CHECKED · R05–R06 NOT_RUN

Study p08_bindings.py and tests/test_bindings.py (17 cumulative tests).
Document.ParameterBindings.ForwardIterator pairs an InternalDefinition with its binding.
Document.GetElement(definition.Id) is a local lookup. Only SharedParameterElement.GuidValue
crosses document boundaries as parameter identity. Verify InstanceBinding/TypeBinding,
Categories and Definition.GetDataType against SpecTypeId.String.Text. Capture definition
GUID, parameter group, type and category checkbox screenshots. Group stays manual.
A different stable spec should yield MISMATCH, an unreadable type NOT_EVALUATED.
Use separate copies for the same-name wrong-GUID case (MISSING and EXTRA) and changed
binding/category case (two mismatches).

## M05 · 81f7784 · STATIC_CHECKED · R07–R11 NOT_RUN

Study p08_active.py, tests/test_active.py and the pushbutton script.py in VDC.tab /
Content Tools.panel. Use README installation steps in Revit 2024.3 English, pyRevit 7.1,
IronPython 2.7, Windows. The live command validates provenance before reading the project.
The provenance label is a manual assertion. Never relabel synthetic data as verified.

1. Finish M00-B per docs/test-environment.md on independent copies. Confirm the three
   templates, two filter definitions and actual shared definition with binding and
   categories. Preserve the initial RVT. Record settings, finalize and close the reference.
2. Create a reviewed REVIT_VERIFIED standard and independent target. Record each controlled
   deviation in tests/revit_expected_results.csv before running. Hash closed copies with
   Get-FileHash -Algorithm SHA256. Save sizes and revision separately from synthetic inputs.
3. Run the command on each copy. Expect all supported required reference findings to pass.
   Reconcile target findings against the real matrix. Capture UI, summary, JSON and CSV.
   Check cancellation produces no output and invalid JSON gives input ERROR. Inspect
   partial failures and unsupported rules even when compliance is 100%.
4. Repeat with the same label. Compare decoded findings ignoring audit_run_id. Record
   Document.IsModified before and after, including any pre-existing edits. Close copies
   without saving and compare disk hashes. Check Excel Unicode, quotes and formula-like
   tokens. A matching hash cannot establish unchanged in-memory state.

## M06 · handoff prepared · acceptance blocked

Follow REVIT_INTEGRATION.md R01–R11. Record date, environment, code SHA, configuration
version, closed model hashes, expected/actual, status and evidence paths per case.
Acceptance requires completed M00-B, reviewed real matrix, local execution and reconciled
reports. Keep screenshots and reports sanitized. System families, graphics, associations,
residential content extensions and write operations remain out of scope.

For Project 09 retain the immutable standard, inventory.json (authoritative even for
empty collections), summary.json and findings together. Join on audit_run_id and
document_key. Check standard_id/version, schema_version and SHA-256 of both JSON inputs
against summary.json. inventory_sha256 covers the snapshot only. Pair the run with the
separate closed RVT manifest. Reject incomplete output, synthetic evidence, ERROR,
NOT_EVALUATED and unresolved identity conflicts for automatic correction. Any later
standardization needs separate approved copies, preview, rollback and re-audit.
