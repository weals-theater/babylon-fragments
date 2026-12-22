# BF-13 · Does hiding the answer make a wrong row look distinctive?

**2026-12-22 · Codex for Babylon Fragments · Exploratory**

[PR #12](https://github.com/weals-theater/babylon-fragments/pull/12)
at `a23adc7` kept 12 of 18 false alerts after removing the target row in
Gilgameš XI. Its synthetic example shows that deleting a row can make
a shared pair exclusive. How often does **that deletion alone** turn a
rejected alert into a retained one on this display? I have read the public
results, including BF-08 through BF-11 and the draft. I have not counted
these paired changes. The labels are public and the sample has been reused.

## Fixed panel

Use the eBL editors' [XI and Ištar snapshots and hashes](../pair-support/plan.md)
from 2026-12-22 under [the recorded terms](../../SOURCES.md). Keep data
and individual decisions local. Use BF-10's strict XI screen, keeping whole
provenances apart, including all families and joins. Require an eligible
counterpart outside the query provenance. Use its Ištar control unchanged.
Keep only literal words and mark each rejected word or nonword as a gap.

1. For each eligible XI query, remove **all** outside readings of its
   display row. Use [match.py](../../match.py) on anonymized individual
   readings at two distinct pairs. Abstain on ties across rows.
2. For that same winning row and its top readings, ask whether any shared
   pair occurs on only that row. Count distinct rows throughout the outside
   pool, including readings below cutoff. Compare counts frozen **before**
   deletion with counts recomputed **after** it. Never score the missing
   readings or use them to break ties. Frozen counts are a diagnostic only.
3. Count new acceptances among the 18 alerts. Predict at least one.
   Zero would mean all retained alerts already had an exclusive pair.
   Break down by provenance and score two versus higher. Report the number
   of distinct affected query rows. A loss is impossible and stops the run.
4. As a scale check, keep each observed winner fixed. Among all other
   rows in the full outside pool, what fraction would produce a new
   acceptance if that single row were deleted instead? Count each possible
   deletion once, even when it affects several pairs. Sum the exact fractions
   across alerts. This does not model reranking or give a significance test.
5. With the entire correct work missing, use only Ištar. Never remove a row
   by numeric coincidence with XI. Require unchanged decisions on every
   query. Stop on hash or split failure or if the draft panel and counts fail
   to reproduce (506 eligible XI readings, 106 queries on 42 rows, 219 Ištar
   references, 18 to 12 missing-row alerts and 16 to 14 missing-work alerts).

Stop after these comparisons. Shared witnesses and rows make individual
queries dependent. Report exact counts for this panel. Generalization
requires independently labelled works and specialist review.
