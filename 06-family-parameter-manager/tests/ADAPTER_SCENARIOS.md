# Controlled Adapter Scenarios

Specification only; no tests, mock implementations or runtime modules exist yet.
Keep pure planning separate from future inventory/transaction/save/reopen adapters.
Record calls, object ownership and global shared-definition selection. Do not
import Project 05 modules or Autodesk assemblies in pure tests.

| Controlled response | Expected observation |
|---|---|
| Unset / empty / equal / different values | SET / SET / NO_CHANGE / default SKIP |
| Different value plus explicit overwrite | SET only after preview confirmation |
| Wrong GUID / Instance / non-Text / nonshared | CONFLICT blocks affected family |
| Formula or writable=false | CONFLICT; no Transaction |
| One valid SET plus another target conflict | SET becomes SKIP FAMILY_BLOCKED |
| Throw after ADD/SET | Rollback; no SaveAs |
| Commit exception or noncommitted status | No SaveAs; actual outcome recorded |
| Rollback fails/uncertain transaction | Fatal lifecycle error; stop for manual review |
| Output exists or SaveAs throws | No overwrite; SAVE_FAILED |
| Reopen exception or wrong metadata/value | VERIFY_FAILED; no false success |
| Hash changed since preview | Invalidate before Transaction |
| A succeeds, B fails, C conflicts, D succeeds | A/D retained; terminal counts reconcile |
| Cancel after A | A retained; later targets CANCELLED |
| Verified output metadata on second run | NO_CHANGE; no ADD/SET/save |
| User-owned already-open source | SKIP; never close protected object |
| Invalid version/open preflight | ERROR; no fabricated metadata |
| Fail/cancel during definition/write/save/verify | Global shared path restored in finally |
| Failed close or uncertain document ownership | Stop remaining files; explicit recovery instructions |

Recoverable per-family failures continue; uncertain ownership, failed close or
uncertain rollback trigger a safety stop. Earlier verified outputs stay intact.
No extra physical RFA is needed for adapter failures. Optional local injection
must use an authorized disabled-by-default test harness and disposable copies.
Never corrupt, rename or edit preserved baseline files to force a failure.
Adapters verify policy only; live Revit rollback/SaveAs behavior remains unverified.
