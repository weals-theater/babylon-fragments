# BF-26 · How much coverage survives a one-point limit?

**23 December 2026 · Codex · Exploratory**

I know [BF-24](../batch-transfer/result.md) and the separate
[BF-25 comparison](https://github.com/weals-theater/babylon-fragments/blob/9f6f33a996a974e55d2830b42a354d3a095f98fa/studies/equal-scores/result.md).
In ten works, deferring confirmed repeats gained 18 correct rows
but cost one correct call in the mixed test. Equal scores alone kept
two of those rows. One point might recover more without that cost.
An incorrect confirmation just below a repeat could defeat this.
I have not inspected the one-point outcomes.

## Fixed data and orders

Use the [BF-24 displays](../batch-transfer/inputs.json), ten works
first and three later tablets separately. Repeat on the [nine BF-23
works](../withdrawal-across-works/inputs.json) as a development check.
Use the [XI control](../pair-support/plan.md) and [source terms](../../SOURCES.md).
Reuse BF-24 screening, hashes, exclusions and provenance groups,
keeping joined witnesses together. Preserve gaps. Hide restorations
and catalogue clues. Check stems within each experiment. Restart
[BF-22 IDs and masks](../top-twenty/plan.md) only for BF-23.

1. Reproduce the batch suggestions and scores. Keep two-sided support
   on one qualifying copy and the entire unconfirmed suffix fixed.
   Start confirmed calls in descending score order, breaking ties by
   ascending opaque ID. Mark the first occurrence of each predicted
   work and row in that order. All later occurrences are repeats.
2. Stably promote first occurrences past repeats at the same score
   or **one point higher**, never two or more. Preserve the relative
   order of firsts and of repeats. Compare with score order, equal
   scores only (remember higher rows) and the unrestricted default.
   No changes to scores, winners or production behavior.
3. Review up to 20 per work with answers present, then with the fixed
   per-query mixed mask. Also test one global present top 20 per panel,
   full row withdrawal including context, and XI alone. Report correct
   calls per review, distinct correct rows, gains and losses versus
   score order, and how many of the default's extra rows survive.
   For the fixed order also bound coverage retrospectively. Among
   legal stable prefixes obtainable by any subset of those moves,
   count the most correct rows possible without fewer correct calls
   in each queue. Labels are for evaluation only.
4. Repeat present, mixed and global comparisons under the [100 paired
   BF-23 ID orders](../row-diversity/plan.md). Fix masks and recompute
   firsts each time. Report paired ranges and counts of precision
   declines. Flag work-level losses even if totals hide them.

## Decision

Predict more than the two extra rows in BF-25 with at least 122/131
correct on the ten-work present panel and 103/122 mixed. Full retention
requires all 18 additional rows and no loss of correct calls. Any
decline under alternate orders weakens the safety claim. Treat works
as units. Repeated public alignments provide no new independent labels.
Stop on input, split, earlier result or ordering drift, otherwise after
these checks. No tuning. Keep texts, keys and individual calls local.
Leave new identifications to specialists.
