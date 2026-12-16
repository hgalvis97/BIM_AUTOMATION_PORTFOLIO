# Technical delivery handoff

## Read first

Read ../README.md, USER_GUIDE.md, ARCHITECTURE.md, CONFIGURATION.md,
CSV_DATA_CONTRACT.md, TESTING.md and MAINTENANCE.md.
../VERIFICATION.md and FINAL_ACCEPTANCE.md are the validation authorities.
../tests/local_results.csv separates original case expectations from
actual outcomes. No conversation access is required to use these documents.

## Revision and history

Branch feature/07-parametric-family-generator has seven original milestones

| Milestone | Commit |
|---|---|
| M00 | 643873d |
| M01 | 1988176 |
| M02 | e5c898c |
| M03 | 8bf2d63 |
| M04 | a40a344 |
| M05 | 3e70cb4 |
| M06 | de34891 |

The material-ID fix and M03 record are in fd51c74. Instance-ID serialization,
graphical-view handling, diagnostics and regression coverage are in 919f029.
This closure revision includes the delivery documentation, cleanup and icon.
Individual milestone commits remain available. Check Git remote refs for
publication status. No other project worktree is modified by this delivery.
## Runtime delivery

Keep src/, config/, examples/, fixtures/ and all three selected RFA inputs
at their current project-relative paths. pyRevit discovers the extension
under src. Add that directory to custom extension search paths and reload.
Use the supported Windows/Revit/pyRevit/IronPython versions in README.md.

The seed and original are each 487424 bytes with SHA-256
A0EE6FDCF502439E1FE803654337C7C8681C5EB0A0097626C9FAFE61D6F322B5.
The saved flexing snapshot is 819200 bytes with SHA-256
0D2DCFCF648DF9A76A650188C28807EB557B5F775567E21E6CE29414D62A41CE.

The reviewed generated output is local outputs/p07_k0ckdk/P07_Cabinet.rfa.
The original reviewed SHA-256 was
2651788480DDA708B135042EAC11F45F321059E732B7DB0BF1F6643DC369F9FB.
That local RFA was subsequently modified. Its current SHA-256 is 0B3C6660D8A1CD94FDC0D1980E4E29081864BC11233FABD6281F04852F32BBFC and its size is 835584 bytes. It no longer qualifies with the old manifest. Regenerate before any new placement.
Another developer can regenerate a new run from the same inputs.

## Known defects corrected locally

- Material and instance ElementId.Value fields now convert to Python int
  before JSON serialization.
- Placement obtains UIDocument.ActiveGraphicalView, preserving the graphical
  floor plan when Project Browser has focus.
- Destination diagnostics identify the rejected condition and document.
- An Elevation or 3D view remains an unsupported placement context.

A successful placement run is p07_ide5iy. The second-load rejection is
p07_69siuo. INT-04's negative Revit case, generation cancellation and
controlled SaveAs failure remain unexecuted. See FINAL_ACCEPTANCE.md.

## Remaining delivery actions

The user-approved cleanup has been applied. See CLEANUP_PROPOSAL.md and
cleanup_inventory.csv for the executed scope and preservation references.
No application logic changed during cleanup.

Review the closure revision containing the existing M05 fixes and
documentation. The fixture inventory count was adjusted. No tests were rerun in DOCUMENT mode. A separate final validation passed all 29 tests, 55 XML signatures and the hosted IronPython smoke check. Commit, publication, main integration and worktree
removal remain pending authorization.

Suggested closure commit

```text
docs(p07): finalize technical delivery and document validation limits
```

The existing M05 fixes may be reviewed as a separate runtime-fix commit.
All individual M00-M06 commits are retained.
