# Test environment and manual plan

M00 is closed with seven user-reported valid tuples and three deliberately invalid rows. See [manual observations](manual_observations.csv) and [integration procedures](../REVIT_INTEGRATION.md).

Manual screenshots support parameter inspection, initial values, a new width edit and the reported height test. Additional accepted tuples rely on user confirmation. No exhaustive warning review or full saved-type verification was recorded.

For future local integration, preserve the pristine seed and create independent working/output copies. Follow REVIT_INTEGRATION.md; record requested versus actual values, warning messages, evidence, environment and commit. All cases in expected_results.csv remain NOT_RUN until the actual tool exists and is run in Revit.

Cloud may verify pure catalog behavior after implementation approval. Do not equate Cloud tests or static checks with Revit execution.
