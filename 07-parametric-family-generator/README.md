# Parametric Family Generator

Generate new residential cabinet family types from a CSV using an existing parametric seed. Geometry creation from scratch is outside the MVP.

## Current status

M00 is CLOSED with a user-approved reduced scope of seven valid configurations and three intentionally invalid rows. The original, pristine seed, saved manual flexing family, and screenshots are available. No automation tool has been implemented. All automation integration tests are **NOT_RUN**.

Target: Autodesk Revit 2024.3, English UI, pyRevit 7.1, IronPython, Windows. Codex Cloud can inspect fixtures and develop compatible source; it cannot certify Revit geometry or integration.

## Resources

- [Development plan](PLAN.md)
- [M00 acceptance checklist](docs/M00_ACCEPTANCE.md)
- [Seed and parameter inspection](docs/SEED_FAMILY.md)
- [CSV contract](docs/CSV_DATA_CONTRACT.md)
- [Manual observations](tests/manual_observations.csv)
- [Expected results](tests/expected_results.csv)
- [Fixture inventory](docs/FIXTURE_INVENTORY.md)
- [Fixture hashes](fixtures/manifest.json)
- [Cloud handoff](CODEX_CLOUD_HANDOFF.md)
- [Local Revit validation](REVIT_INTEGRATION.md)
- [Evidence index](screenshots/README.md)

## Safety and Git

The original and seed are immutable inputs. Use disposable copies for writes; save generated output under outputs/. Keep the ten existing seed types and count newly generated types separately.

Selected test binaries are intentionally tracked for Cloud availability. Project-level attributes disable text conversion and merging for Revit binaries. Numbered backups, temporary files, journals, caches and private instructions remain excluded. No global ignore rules were changed.

Branch: feature/07-parametric-family-generator, created from common main baseline eff18a9e51e9cf2c93b51d16c688ef74e699e1bc. Commit, push and merge require approval. Cloud implementation requires the chief agent's review and a separate implementation instruction.
