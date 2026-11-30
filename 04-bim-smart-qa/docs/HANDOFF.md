# Project 04 technical handoff

BIM Smart QA Auditor is a read-only pyRevit portfolio prototype. It inventories host-model categories and audits selected Doors, Windows, Walls, Floors and Roofs. The demonstrated Revit workflow covers discovery, the Default profile, findings, element navigation and CSV export. The [validation log](VALIDATION_LOG.md) lists the evidence and remaining checks.

## Code map

All paths below are relative to `src/SmartQATools.extension/` inside Project 04.

| File | Responsibility |
|---|---|
| [Smart QA script](../src/SmartQATools.extension/VDC.tab/Quality%20Control.panel/Smart%20QA.pushbutton/script.py) | `main()` validates the active model, scans the inventory and prompts for categories and profile. `audit_selected()` coordinates extraction and evaluation, renders the result and offers CSV. |
| [model_scanner.py](../src/SmartQATools.extension/lib/smartqa/model_scanner.py) | Resolves supported Revit categories and shares eligibility logic with extraction. |
| [element_extractor.py](../src/SmartQATools.extension/lib/smartqa/element_extractor.py) | Reads built-in parameters, caches type data within the run and converts lengths and areas. Issues and read states travel with each record. |
| [qa_rules.py](../src/SmartQATools.extension/lib/smartqa/qa_rules.py) | Defines base rule IDs, applicability and individual outcomes. |
| [profiles.py](../src/SmartQATools.extension/lib/smartqa/profiles.py) | Resolves active rules and prerequisites, validates JSON and defines the optional instance Comments rule. |
| [rule_engine.py](../src/SmartQATools.extension/lib/smartqa/rule_engine.py) | Builds category-wide Mark indexes, evaluates records, orders findings and reconciles audit counts. |
| [csv_exporter.py](../src/SmartQATools.extension/lib/smartqa/csv_exporter.py) | Defines CSV v1 column order, renders rows and writes the destination via a temporary file. |

## Data contracts

**Inventory rows** carry `category_key`, `category_name`, `count` and `supported`. The category key comes from the built-in Revit identity for supported categories. Use the display name only for presentation or a validated profile category label.

**Extracted records** carry category, instance and type IDs, `unique_id`, family, type resolution state and parameter reads. Reads carry state, value, source (`INSTANCE` or `TYPE`), detail and unit when available. A missing, blank, incompatible or unreadable value stays distinct from a real zero. For opening dimensions, instance fallback is limited to absent or empty type values.

**Audit results** carry run identity, scope, profile and rule versions, active rule IDs, evaluations, findings and coverage metrics. `COMPLETED` describes execution. Evaluations can still be `NOT_EVALUATED` when data is unavailable. `INCOMPLETE` indicates a scope discrepancy or category read failure. `CANCELLED` suppresses the normal result and export. Findings include `FAIL` and `NOT_EVALUATED` results. `SKIPPED` and `PASS` contribute to coverage counts separately.

**CSV v1** uses the ordered `HEADERS` tuple in the exporter. The [column dictionary](MASTER_GUIDE.md#72-csv-schema-v1) explains the original contract. Current exports use `mm` for length and `m2` for area, and carry the selected profile label in `ProfileName`. `RelatedElementIds` lists the other IDs in the same duplicate group. The report shows up to 500 findings. CSV contains the full finding set. The tracked sample exports can be used to verify column order and related IDs.

## Making a change

- **New category:** register its stable built-in identity in the scanner. Add extraction for its own parameter storage type, measurement specification and input source. Attach rules to that category and verify the audit count and report in Revit with a selected sample instance.
- **New rule:** give it a stable ID and explicit applicability. Set its required input and expected condition. Update profile prerequisites if it depends on another rule. Test both available and unavailable inputs.
- **New profile policy:** validate the configuration before extraction and map the policy to supported parameter IDs. Keep the default profile behavior stable unless the change calls for a new default. Verify that the scoped evaluation count changes only for the selected rules.
- **Report or CSV:** compare findings by `AuditId`, `ElementId` and `RuleId`. Exercise a live link with the audited model active. Verify CSV count, schema and cancellation when these paths change.

## Portfolio handoff

Suggested entry for the root portfolio index. The root README already contains local edits. Apply this entry separately when you are ready to review those edits together.

> **04 — BIM Smart QA Auditor**. Read-only pyRevit model inventory and configurable audits for doors, windows, walls, floors and roofs. Review findings in Revit and export them to CSV.

Use `04-bim-smart-qa/README.md` as the link target from the root README.

The implementation and evidence baseline is `da0f285` on `feature/smart-qa-auditor`. Earlier milestones are `81af9c2` (discovery and initial rules), `d108e73` (category expansion), `1e463cf` (report and CSV), and `774e4d7` (scope and cancellation). M06 documentation is a separate change. Remaining extension points include validating alternate profiles live, adding category-specific policies and testing larger models. Publication and merge are handled by the maintainer.
