# Actual filter diagnostic and narrow normalization correction

Evidence: tests/evidence/revit-filter-diagnostic-01/filter-trees.json.
Execution: actual Revit diagnostic, not a simulated DB test.
Document: sample-models/reference.rvt.
Revit version: 2024.3.30; build 24.3.30.11.
Python runtime: IronPython 2.7.12 on .NET Framework 4.8 (64-bit).
Document.IsModified before=false, after=false.

## Confirmed cause

Both required filter definitions have this real structure:
LogicalAndFilter (one child, non-inverted)
  ElementParameterFilter (one rule, non-inverted)
    FilterStringRule, FilterStringEquals, instance Comments.

RES_Doors_QA literal: REVIEW.
RES_Walls_Exterior literal: EXT.
The earlier direct-only reader rejected the outer LogicalAndFilter before reaching
these valid simple string rules. This explains the two NOT_EVALUATED rule findings.

## Correction and boundary

p08_views.simple_rule now unwraps non-inverted LogicalAndFilter nodes only when each has
exactly one child (maximum nesting 16), then applies the existing direct-rule checks.
Multiple-child AND, OR, inverted filters/rules, other evaluators and other parameters remain
unsupported. No standard/model rule was changed to manufacture a PASS.
The diagnostic's Interior integer rule remains outside the string-rule comparison scope.

Static source parsing and actual diagnostic structure checks passed.
Actual auditor execution with the correction: NOT_RUN, pending pyRevit Reload and rerun.
Keep the previous failed/incomplete audits as original evidence.
The temporary diagnostic button may be removed from the ribbon after acceptance, while
its exported JSON and source are retained as reproducible evidence.
