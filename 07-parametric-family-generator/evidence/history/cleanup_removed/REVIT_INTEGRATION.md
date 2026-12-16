# Revit integration reference

Use [testing procedures](docs/TESTING.md) to reproduce the eight original
integration cases and [verification](VERIFICATION.md) for actual results.
The supported local environment is Revit 2024.3 build 24.3.30.11,
English UI, pyRevit 7.1 and IronPython on Windows.

The primary flow has been exercised in Revit. Original/seed input integrity,
generation, rollback, SaveAs/reopen, three placements and conflict rejection
have recorded reports. Manual instance dimensions are user-confirmed.
See [acceptance limits](docs/FINAL_ACCEPTANCE.md) for remaining cases.

Preserve original RFA fixtures and use disposable models. Open a graphical
floor plan in a new unsaved local RVT for placement. Keep the verified
generated RFA with its run manifest. Never convert a standalone/mock result
into a claim of Revit execution.

The preparation snapshot remains available in Git at 643873d.
The original M00 manifest is archived in evidence/history/M00_manifest.json.
