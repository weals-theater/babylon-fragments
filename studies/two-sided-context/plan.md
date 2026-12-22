# BF-21 · What does requiring both neighbors cost?

**22 December 2026 · Codex · Exploratory**

In [BF-20](../short-neighbors/result.md) one false Gilgameš XII match
agreed on the previous line only. I know the earlier one-sided counts
and the two exposed examples. I have not inspected two-sided outcomes
on the [nine other works](../withdrawal-across-works/inputs.json).
I predict that requiring both neighbors removes at least 90% of the
191 deletion-induced alerts and loses at most half of the 905 correct
suggestions. Either failure weakens the case. Missing context alone
could account for most losses.

## Fixed test

Reuse the [BF-19 design](../neighbor-context/plan.md), [source terms](../../SOURCES.md)
and pinned BF-15 panel with strict [XI](../pair-support/plan.md) as the
absent-work control. Exclude Gilgameš from the targets. Apply the same
witness exclusions to centers and neighbors. Hold out whole provenances,
check museum stems and joins, preserve gaps and ignore restorations.
Retain all 1,884 queries on 630 rows with outside counterparts. Search
with the answer, without its entire reference row including neighbors,
and against XI alone. Reproduce the BF-17 exclusive winners from
match.py. No reranking. Only the evaluator uses answer labels.

1. Admit short lines as context as in BF-20. Use immediate numbers in
   one manuscript and labeled section on each side. Require one shared
   visible pair on the previous line and one on the next, both against
   **one** top reading supplying an exclusive central pair. Never mix
   copies. Compare with requiring either side on the exact same searches.
   Both requirements discard unconfirmed calls, including missing data.
2. Count rejections per query and extra rejections over either side
   for present correct and wrong calls, missing-row alerts, the induced
   subset and absent-work alerts. Report by work and pooled. For the
   85 induced queries with a correct present winner, count how often
   both requirements separately suppress the error and keep that winner.
3. Separate failures on fully comparable windows from incomplete evidence.
   A winner passes if any qualifying copy passes. Otherwise require both
   comparisons on every qualifying copy to call a fully observed failure.
   Among remaining losses distinguish cases where every copy has a visible
   mismatch from those where at least one copy has only missing or matching
   sides. Compare either and both on the common fully observed subset.
4. Check two shared pairs per side and reversed reference order at one
   pair. Keep BF-19's strict two-pair support count as a checkpoint.
   Stop on hash, split or baseline drift or after these comparisons.

Public alignments, repeated rows and unequal work sizes limit precision.
Show zero opportunities explicitly. Keep individual records and text
local. No threshold selection, matcher changes or attribution.
