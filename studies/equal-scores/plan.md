# BF-25 · Can tie breaking alone keep the coverage gain?

**23 December 2026 · Codex · Exploratory**

I know the [BF-24 outcomes](../batch-transfer/result.md). With answers
present the default gained 18 correct rows at unchanged precision.
With some answers missing it gained two rows but cost one correct
call. I have not measured deferral within equal scores or the best
possible coverage at fixed scores. Preserving score order might keep
strong correct repeats, but only a tie straddling rank 20 can change
which calls get reviewed. A false call can still win such a tie.

## Fixed inputs and comparison

Reuse the [BF-24 plan](../batch-transfer/plan.md) and [register](../batch-transfer/inputs.json),
including the ten works as the primary panel and three later tablets
separately. Check [BF-23](../row-diversity/plan.md) separately on its
[nine development works](../withdrawal-across-works/inputs.json).
Reuse the [XI control](../pair-support/plan.md), hashes, witness
exclusions and [source terms](../../SOURCES.md). Keep related witnesses
together by provenance, check museum stems within each experiment,
preserve gaps and withhold restorations and catalogue hints. Keep
the BF-22 ID and mask sequences, restarting at zero for BF-23 only.
These are repeat analyses of public editorial labels.

1. Reproduce the full batch searches. Fix unique exclusive winners,
   same-copy support on both numbered neighbors and all scores.
   Compare confirmed-first score order (no deferral), the current
   default (defer confirmed repeats across scores) and the following
   rule. Within each confirmed score, stably move the first call for
   each **previously unseen predicted work and row** ahead of repeats.
   Count rows seen at higher confirmed scores as repeats. Never cross
   a score boundary or reorder the unconfirmed suffix. As a sensitivity
   check reset the seen set at every confirmed score. Use no answer
   labels for any ordering. Leave production behavior unchanged.
2. Compare up to 20 per work, with answers present and under the fixed
   mixed withdrawal mask. Also compare a single present top 20 per
   panel, all answer rows withdrawn including context, and XI alone.
   Count reviews, correct calls, distinct correct rows, rows gained
   and lost relative to score order and overlap with the default gains.
   Report by work. Only after ranking, bound the distinct correct rows
   any confirmed tie order could reach. Add the correct rows above
   the cutoff tie to the smaller of available slots and additional
   correct rows in that tie. When no confirmed tie crosses the cutoff
   the selected set is fixed.
3. Use the [100 paired BF-23 tie orders](../row-diversity/plan.md) on
   present, mixed and global queues. Report ranges of paired changes
   in coverage and correct calls, and how often precision declines
   against the corresponding score order. Keep the mask fixed.

## Prediction and stopping rule

Full retention requires at least 85 correct rows and 122/131 correct
calls on the primary panel. Report partial retention as the net gain
over 67 divided by 18. Predict a positive but smaller gain with no
loss of correct calls in either fixed present or mixed comparison
(mixed baseline 103/122). Any precision decline in the alternate
orders weakens the safety claim. Count works as units. Identify
local losses even when pooled counts hold. Stop on split, input,
checkpoint or permutation drift, otherwise after these comparisons.
Keep texts, IDs, answers and individual calls local. No tuning or
new attribution.
