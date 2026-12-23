# BF-31 · Does a six-point gap preserve correct calls?

**23 December 2026 · Codex · Exploratory**

I know the [batch baseline](../batch-transfer/result.md) and tests
of [equal scores](https://github.com/weals-theater/babylon-fragments/pull/25),
[one](https://github.com/weals-theater/babylon-fragments/pull/26),
[two](https://github.com/weals-theater/babylon-fragments/pull/27),
[three](https://github.com/weals-theater/babylon-fragments/pull/28),
[four](https://github.com/weals-theater/babylon-fragments/pull/29) and
[five points](https://github.com/weals-theater/babylon-fragments/blob/dced1fcdbd1f0c5954645a6ea1c7605fd97d515b/studies/five-points/result.md).
Five covered 83 rows at 122/131 correct on the primary present panel.
Across mixed tie orders Five lost correct calls against score order
in 83 of 100 cases. I have not seen the six-point outcomes. A wider
gap may recover another distinct correct row, admit a false first or
change the order without changing which calls reach review.

## Fixed comparison

Reuse the [ten primary works and three later tablets](../batch-transfer/inputs.json)
in separate panels, the [nine development displays](../withdrawal-across-works/inputs.json)
and the [pinned Gilgameš XI control](../pair-support/plan.md).
Keep the [BF-24 exclusions](../batch-transfer/plan.md), [source
terms](../../SOURCES.md) and [BF-22 masks and IDs](../top-twenty/plan.md)
with the offset reset for development. Hold whole provenance groups
out, keeping joins and duplicate records together. Preserve gaps and
line boundaries. Mask restorations and catalogue hints. Works are the
units. Repeated calls and earlier exposure limit independence.

1. Fix batch winners and both-side confirmations from one qualifying
   copy. In the confirmed group mark first occurrences of predicted
   work and row in descending pair score then ascending opaque ID
   order. A first can pass repeats up to **six original points**
   stronger. Prevent larger crossings even through chained moves.
   Keep each internal order and the entire unconfirmed suffix.
   Compare score, ties only, one through six points and the
   unrestricted default. Rank before evaluating labels.
2. Take up to 20 per work with answers present and with the mixed
   mask. Also take one global present top 20 per panel. In controls
   withdraw every answer row from reference candidates and context
   or offer only XI as the reference work.
3. Against score and five points count distinct correct rows gained
   and lost, correct exits, correct entrants and net loss. Measure
   overlap with the default gains and check whether the same calls
   are selected. Bound attainable coverage with no loss of correct
   calls in each fixed queue under the six-point rule.
4. Repeat present, mixed and global comparisons with [100 paired tie
   orders](../row-diversity/plan.md), recomputing firsts with masks
   fixed. Report changes by work and panel. Pair Five and Six losses
   against Score to separate inherited, new, worsened and recovered
   declines. For losses against Five examine incoming errors by score
   and answer availability.

Predict more than 83 distinct correct rows at 122/131 or better in
the fixed primary present lists and at least one mixed decline
against Five among fixed and alternate orders. Any precision loss
weakens a safety claim. Stop at these comparisons or on input, split,
prior count or ranking drift. No tuning, matcher edits or attributions.
Keep readings, private labels and individual outcomes outside Git.
