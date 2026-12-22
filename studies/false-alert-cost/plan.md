# BF-16 · What does it cost to reject false alerts?

**22 December 2026 · Codex · Exploratory paired comparison**

[BF-15](../withdrawal-across-works/result.md) retained 327 false alerts.
Of these, 191 gained an exclusive pair only after the correct row was
removed. A live search cannot see that row. Can the fraction of visible
evidence matched help reject those alerts while preserving correct hits?
Short or damaged readings might give misleadingly high coverage.

## Fixed panel and endpoints

Use [the same files and exclusions](../withdrawal-across-works/inputs.json)
and [source terms](../../SOURCES.md#bf-15--nine-works-beyond-gilgameš)
as BF-15, including the separate Gilgameš XI control. I know the published
counts and earlier margin and position studies. The new paired outcomes
are unseen. The editions are public. Keep readings and individual outcomes
local. Preserve rejected words as gaps. Hold out entire provenances and
all joined pieces. Keep the strict Library screen and outside counterpart
requirement. Do not replace the single-provenance Nabû sample.

Repeat three searches on the same 1,884 queries. Leave the answer available,
remove every copy of its row, or search only XI. Use [match.py](../../match.py)
at two distinct visible pairs and require a unique best row. Keep the
BF-15 rule of at least one shared pair exclusive to that row in one top
reading. Include every currently searchable reading when counting rows.
The effects of extra filters are relative to this rule. Also report the
raw matcher. Never promote a runner-up or pool evidence across readings.
Only the evaluator may identify correct rows or the 191 cases. Determine
the latter by checking the winning pairs against the omitted readings
**after** decisions. Stop on snapshot or split drift or failure to reproduce
the BF-15 per-work panel, alert and control counts.

## Alternatives fixed before calculation

A single top reading must supply both exclusivity and the following test.
Counts are of distinct pair types. Use all visible pairs, preserving gaps.
Each rule is applied separately in this order.

1. **Half the query** (primary). Match at least half its pairs.
2. **Third of the query**. Match at least a third.
3. **Half of either**. Match at least half the query or half the candidate.
4. **Three or half**. Match at least three pairs or half the query.
5. **Three pairs**. Match at least three.
6. **Lead of two**. Beat the best different row by at least two pairs.
   Include one-pair rivals and use zero for no rival.
7. **Two exclusive pairs**. Both must be exclusive to the winning row.
8. **Separate positions**. An exclusive pair and another distinct shared
   pair must have nonoverlapping occurrences in both readings. Try all
   occurrences. Never bridge a gap.

## Decision and uncertainty

Predict that the primary rule removes a larger share of the 191 alerts
than it loses of the correct BF-15 suggestions with the answer present.
Compare exact fractions pooled and by work. A tie or reversal weakens
the prediction. Report all 327 and both subsets, errors with the answer
present, absent-work alerts, and losses among correct calls on the same
191 queries. Count how often a veto removes the false alert but preserves
a previously correct call for that query. Empty denominators are undefined.

As a sensitivity check, select a rule on all other works and evaluate it
on the excluded work once. Use two illustrative maximum training losses
of correct calls, 5% and 10%. Include keeping BF-15 unchanged. Maximize
the number of the 191 training-subset alerts rejected subject to the cap.
Break ties by fewer correct calls lost, then prefer the unchanged rule
followed by the order above. Never use the excluded work to pick a rule.
Report pooled held-out outcomes and breaches per work. These budgets are
examples, with no assumed exchange rate between false and correct hits.

Stop after these comparisons. Shared rows, a common control, prior exposure
and selection of editions limit generalization. Describe surviving errors
and lost correct matches. No new attribution or change to the default
matcher follows from this check.
