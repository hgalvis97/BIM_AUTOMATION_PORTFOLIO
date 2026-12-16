# Local validation evidence

Captured during local Revit validation on 2026-12-14 and 2026-12-15.
The reports are exact snapshots from ignored local outputs. Generated
RFA source remains at outputs/p07_k0ckdk/P07_Cabinet.rfa in the original
worktree and is not duplicated here. Reproduce generation from the seed
and valid catalog on another checkout.

## Recorded runs

- [p07_chjavw](runs/p07_chjavw/manifest.json)
- [p07_vuzvqz](runs/p07_vuzvqz/manifest.json)
- [p07_sb561n](runs/p07_sb561n/manifest.json)
- [p07_ljqzkr](runs/p07_ljqzkr/manifest.json)
- [p07_j6b4ej](runs/p07_j6b4ej/manifest.json)
- [p07_f_pm3y](runs/p07_f_pm3y/manifest.json)
- [p07_cralnw](runs/p07_cralnw/manifest.json)
- [p07_oxymvd](runs/p07_oxymvd/manifest.json)
- [p07_k0ckdk](runs/p07_k0ckdk/manifest.json)
- [p07_ide5iy](runs/p07_ide5iy/manifest.json)
- [p07_69siuo](runs/p07_69siuo/manifest.json)
- [p07_m3evzy](runs/p07_m3evzy/manifest.json)
- [p07_o47mqu](runs/p07_o47mqu/manifest.json)

M01 is the positive seed check. M02 is valid preview and two deliberate
rejections. M03 covers rollback and committed trial. M04 covers two
Generate RFA rejections and successful SaveAs/reopen. M05 covers placement,
conflict rejection and the browser/elevation diagnostics.

## Screenshots

- [m03-rollback](screenshots/m03-rollback.png)
- [m03-batch](screenshots/m03-batch.png)
- [m04-mixed-rejection](screenshots/m04-mixed-rejection.png)
- [m04-invalid-rejection](screenshots/m04-invalid-rejection.png)
- [m04-values-verified](screenshots/m04-values-verified.png)
- [m04-type-inventory](screenshots/m04-type-inventory.png)
- [m04-combined-dimensions](screenshots/m04-combined-dimensions.png)
- [m05-placed](screenshots/m05-placed.png)
- [m05-project-3d](screenshots/m05-project-3d.png)
- [m05-conflict](screenshots/m05-conflict.png)

These are unchanged user-supplied captures. A screenshot proves only visible
content. Geometry stays NOT_RUN in the automatic JSON because visual
review is a separate human activity. Do not rewrite original run reports
to claim a visual result.

evidence/hashes.json records snapshot sizes and SHA-256 hashes. It excludes
itself to avoid a circular hash dependency. All eight case outcomes and
limitations are summarized in ../tests/local_results.csv. Historical
source errors with empty manifests remain in local outputs and are
explained in VERIFICATION.md.

## Delivery preservation

The original M00 manifest is preserved in history/M00_manifest.json.
Remaining diagnostic output reports were copied exactly into history/runs
before proposing removal of their raw output folders. Empty manifests are
retained as forensic artifacts and do not establish successful execution.
User-confirmed instance dimensions are recorded in VERIFICATION.md. No
dimensioned screenshots were supplied. The approved cleanup has been applied. Superseded documents are preserved exactly under history/cleanup_removed. Historical links retain original project-relative paths.

The ignored local generated RFA subsequently changed hash. The snapshots
retain the original successful results. Regenerate the output for new
placement instead of pairing modified bytes with the old manifest.
