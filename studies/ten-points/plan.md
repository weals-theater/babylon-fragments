# BF-35 · Does a ten-point gap bring the remaining lines forward?

**23 December 2026 · Codex · Exploratory · Base 27bee77**

I know the [nine-point results](../nine-points/result.md) and the
earlier comparisons on the same alignments. Nine found 85 distinct
correct lines at 122/131 correct, or 80 at 102/122 with some answers
hidden. It already selected the same suggestions as unrestricted
search at the full review budget. At five of 123 earlier cutoffs it
still showed one fewer line. I have not inspected the ten-point order.

## Questions and predictions

1. Predict no substitutions against Nine or unrestricted Default in
   any full list. The stable ordering of firsts and repeats already
   selects the maximum number of firsts. Even a wrong-for-wrong swap
   would refute the prediction.
2. Predict at least one gain in distinct correct lines over Nine at
   a shorter cutoff on the primary fixed present lists, without losing
   a correct call at any such cutoff. A larger required crossing could
   leave all five deficits intact. A wrong first could displace a
   correct repeat, as in the earlier Dialogue of Pessimism comparison
   with score order.
3. Check how many of the five gaps close. In the fixed present lists
   these are reviews 9–11 of the Syncretistic Hymn to Marduk and 16–17
   of the Syncretistic Hymn to Gula. Check actual IDs as well as counts.
   Require zero positions different from Default in every fixed and
   paired review list to claim identical order. Report residual differences.

## Frozen design

Reproduce BF-34 first. Use [ten primary works and three later tablets](../batch-transfer/inputs.json)
separately, [nine development works](../withdrawal-across-works/inputs.json)
and the [Gilgameš XI control](../pair-support/plan.md). Keep the same
[source terms](../../SOURCES.md), [screen and exclusions](../batch-transfer/plan.md)
and [IDs and masks](../top-twenty/plan.md), resetting the offset for
development. Keep duplicate records, joins and common provenance together.
Preserve gaps and boundaries. Exclude modern restorations and catalogue
clues. Stop if a hash, split, baseline or search checkpoint changes.

- Lock batch winners and both-side confirmations. Within confirmed
  calls mark the first occurrence of each predicted work and row in
  descending score then ascending opaque ID order. A first can pass
  repeats up to ten original points stronger. Check nonadjacent moves.
  Preserve both internal orders and the unconfirmed suffix. Compare
  Score, ties, one through ten points and Default before using labels.
- Review up to 20 per work with answers present and in the mixed mask,
  plus a single pooled present top 20 per panel. Include full row
  withdrawal and XI-only controls. Withdraw every reading of a masked
  row from candidates and context without bridging gaps.
- Against Nine, Score and Default count query–work substitutions,
  correct exits and entrants, net losses, distinct correct work–row
  locations gained and lost, and positions changed. Bound coverage
  at the Score correct count or better in each fixed list. At every
  shorter nonempty prefix, count cutoffs with more or fewer correct
  lines and correct calls. Identify the affected works and fixed budgets.
- Repeat present, mixed and global lists for [100 paired tie orders](../row-diversity/plan.md).
  Mark firsts anew with masks fixed. Pair losses by work and order.
  Check incoming errors and answer availability for any new decline.
  Verify independently by direct enumeration of legal selections.

Works are the units. Nested lists and tie orders repeat evidence.
Stop at these comparisons. Keep readings and individual labels out of
Git. No tuning, production changes or new attributions.
