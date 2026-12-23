# BF-34 · Does a nine-point gap change which lines a reader sees?

**23 December 2026 · Codex · Exploratory · Base 1fe491e**

I know the [eight-point comparison](../eight-points/result.md). On ten
works Eight covered 85 correct lines at 122/131 correct with answers
present and 80 at 102/122 with some hidden. Seven and Eight selected
the same calls as unrestricted search in every full review list. With
answers present, Eight still trailed unrestricted search at six of
123 earlier stopping points. I have not inspected the nine-point order.
The labels and panels are reused.

## Predictions and decision rules

1. Predict identical membership for Nine, Eight and unrestricted Default
   in every fixed and paired list. A wider gap only promotes firsts.
   Eight already selected the maximum possible number at these cutoffs.
   Even a substitution between two errors would disprove the prediction.
2. Predict a gain in distinct correct lines over Eight at one or more
   shorter cutoffs in the fixed primary present lists, with no shorter
   cutoff losing a correct match against Eight there. If every relevant
   crossing requires a gap larger than nine, no gain should appear.
   A wrong first can displace a correct repeat, as in the earlier
   Dialogue of Pessimism comparison against Score.
3. Separately check whether Nine reproduces the exact Default order.
   Require zero differing query IDs by position in every reviewed list.
   Report where any difference remains. Do not tune the gap further.

## Fixed comparison

Reproduce BF-33 before scoring. Use the [ten works and three later
tablets](../batch-transfer/inputs.json) separately, [nine development
displays](../withdrawal-across-works/inputs.json) and [Gilgameš XI](../pair-support/plan.md).
Keep the [source terms](../../SOURCES.md), [exclusions](../batch-transfer/plan.md)
and [IDs and masks](../top-twenty/plan.md) with the offset reset for
development. Keep provenance groups, joins and duplicate records together.
Mask catalogue clues and restorations. Preserve gaps and line boundaries.
Stop on a hash, split or baseline discrepancy.

- Keep the same predictions and confirmations on both adjacent lines.
  Mark firsts by predicted work and row within confirmed calls in
  descending score then ascending opaque ID order. Allow a first to
  pass repeats up to nine original points stronger. Check nonadjacent
  crossings. Preserve both internal orders and the unconfirmed suffix.
  Rank without labels. Compare Score, ties, gaps one through nine
  and Default.
- Take up to 20 per work with answers present and in the mixed mask,
  plus a pooled present top 20 per panel. In controls withdraw each
  answer row completely or offer only XI. Remove all readings of a
  withdrawn row from candidates and context without bridging the gap.
- Against Eight, Score and Default count query–work substitutions,
  correct exits and entrants, net loss, distinct correct work–row
  locations gained and lost, and positions changed. Bound coverage at
  or above the Score correct count per fixed list. For each list of
  length n compare all shorter nonempty prefixes, 1 through n − 1.
  Count cutoffs with more or fewer distinct correct lines and correct
  calls. Show the affected works and fixed cutoffs.
- Repeat present, mixed and global lists under [100 paired tie orders](../row-diversity/plan.md).
  Mark firsts again with the same masks. Check losses by work and
  paired order, including answer availability and scores for new
  losses. Recompute independently using legal moves and direct counts.

Works are the units. Shorter lists and tie orders reuse evidence.
Stop at these checks. Keep readings and individual labels outside Git.
No production ranking change or new attribution.
