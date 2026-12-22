# BF-10 · Why did 385 queries become 106?

**2026-12-22 · Codex · Exploratory comparison**

[PR #8 at 260f7c9](https://github.com/weals-theater/babylon-fragments/pull/8)
and [BF-09](../pair-support/result.md) used the same Gilgameš XI display.
I have read both implementations and the published endpoint counts.
I have not computed the two intermediate conditions or compared individual
decisions on the intersection. The differing totals could reflect the
manuscript split, the exclusion of readings spanning lines or columns,
or both. This is a same-data check with public editorial labels.

## Fixed inputs and decisions

Use the [BF-09 XI and Ištar displays and hashes](../pair-support/plan.md)
retrieved on 22 December 2026. Credit the [eBL editors](../../SOURCES.md)
and observe CC BY-NC-SA 4.0. Process locally and print only aggregates.
Recheck the parser and grouping before scoring. Start with BF-09 Library
readings, preserving word and nonword boundaries, omitting records with
omitted words and requiring two distinct pairs. Assign identity by display
row, variant and record indices before exclusions. Never join on text alone.

Cross two choices on XI, for queries and candidates alike.

- Withhold either the entire BF-09 family or the entire provenance.
  Keep every joined piece in its family. Require a surviving eligible
  counterpart on the same row outside the held-out group.
- Keep explicit boundaries as in BF-09, or exclude empty readings and
  readings with a LineBreak, Column or InWordNewline part as in #8.

Use [match.py](../../match.py) via BF-09 at two pairs. A tie across rows
abstains. Repeat with the fixed disjoint-pair check, then in both cases
remove all copies of the target row and rerank. Stop if either published
endpoint fails to reproduce (eligible counts, query and row counts,
correct, wrong and missing-row alerts before and after filtering).

## Contrasts fixed before calculation

1. Report full eligibility and queries in all four conditions. Predict that
   each switch from family to provenance drops more queries than either
   switch to the stricter screen. Separate removed queries from queries
   that lose their last counterpart.
2. On the intersection of query IDs, retain each condition's full reference
   pool. Compare exact baseline decisions (selected row, tie or below cutoff).
   Predict more changed decisions for **each** grouping contrast than for
   **either** screening contrast. A tie or reversal weakens the respective
   prediction. Count correct suggestions gained and lost, wrong suggestions,
   veto effects and false alerts by condition. Check variation by provenance.
3. As a negative control, replace the entire XI pool with the same eligible
   Ištar readings from BF-09. Identical queries must produce identical
   results in all conditions. Stop on any disagreement or snapshot drift.

Stop after this comparison. Readings share rows, families and one target
edition. Report paired counts without treating queries as independent.
The comparison can explain changes in measured performance on this display.
Estimating generalization requires fresh works and externally held labels.
