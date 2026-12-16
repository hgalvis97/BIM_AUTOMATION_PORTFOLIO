# M00 preparation checks

Executed on 2026-12-13. These are lightweight static/data/Git checks, not tests of an implemented automation tool.

| Check | Actual result |
|---|---|
| Parse project, mapping and whitelist JSON | PASS |
| Catalog sizes | PASS: 7 valid, 3 invalid, 10 mixed rows |
| Whitelist and observation sizes | PASS: 7 each |
| Exact CSV header and unique new names | PASS |
| Valid dimensions positive and finite | PASS |
| Inch-to-millimeter conversions and whitelist correspondence | PASS |
| Integration expected results | PASS: all 8 remain NOT_RUN |
| Original and pristine seed | PASS: both match unchanged Project 05 original SHA-256 |
| Saved flexing snapshot | PASS: expected SHA-256 unchanged |
| Screenshots | PASS: 12 exact SHA-256-matching copies of user attachments |
| Staged RFA bytes | PASS: git hash-object --no-filters equals staged blob ID for all 3 RFAs |
| Binary attributes in Git index | PASS: text/diff/merge unset for RFA |
| Backup, private instructions, journal and output exclusions | PASS: git check-ignore confirms expected project rules |
| Staged path isolation | PASS: only Project 07 paths |
| Staged whitespace | PASS: git diff --cached --check |

The checks used inline PowerShell JSON/CSV parsing and assertions, Get-FileHash, git hash-object --no-filters, git rev-parse, git check-attr --cached, git check-ignore and git diff --cached --check. No Revit process or automation tool was executed by the development agent.

## Limits retained at closure

- Manual acceptance of seven configurations is user-reported; screenshots cover selected observations.
- Complete warning history, exhaustive constraints and every saved/reopened configuration were not independently checked.
- Stable API parameter IDs require local verification; UI labels alone do not establish an enum identifier.
- Transaction, setter, save, reopen, load and placement integration remain NOT_RUN.
- No RVT load/placement fixture exists yet.
- Local staging has not published resources to Cloud. Commit/push and implementation still require authorization.
