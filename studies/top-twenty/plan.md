# BF-22 · Do two matching neighbors improve the top 20?

**22 December 2026 · Codex · Exploratory**

[BF-21](../two-sided-context/result.md) found 242 correct calls and
no wrong calls with support on both sides. Requiring that evidence
lost 663 correct calls. I know these outcomes. I have not inspected
the top 20 by score or context. High central scores alone might
already fill the review budget with correct calls.

## Lock the comparison

Use [BF-21's exact design](../two-sided-context/plan.md), the [nine
displays and exclusions](../withdrawal-across-works/inputs.json), the
[strict XI control](../pair-support/plan.md) and [existing terms](../../SOURCES.md).
Keep provenances and related witnesses together, check museum stems,
preserve gaps and hide restorations. Retain one exclusive winning row
per eligible query and target work. Do not change scores, ties across
central rows or the suggestion set. A correct call locates the query's
editorial row. Only the evaluator sees that label.

1. Assign an opaque tie ID before scoring. Number all strict centers
   from zero in register order then collection order, including centers
   without a counterpart. Use SHA-256 of ASCII `BF22:i`, replacing i
   by that decimal number. Use the same ascending digest in both orders.
2. Baseline ranks by descending central score from match.py. Priority
   moves every BF-21 two-sided confirmation to the front, preserving
   baseline order in both groups. One top reading with an exclusive
   central pair must share at least one visible pair on **each** adjacent
   line in order. Keep every remaining call including unknowns.
3. With the answer present, take up to 20 per work. Report correct
   calls, actual reviews, eligible correct calls, distinct correct rows,
   correct calls entering and leaving, and the mean paired gain per
   work with candidates. Report empty queues. Separately take one
   global top 20. At a tie crossing the cutoff give attainable minimum,
   maximum and uniform expected correct counts for each ordering.
4. As a stress check, replace the present search by its missing-row
   search when the first byte of SHA-256 of ASCII `BF22-mask:i` is
   below 128. Never enter both. Keep the entire withdrawn row out of
   context. Repeat per work. Separately count all missing-row alerts
   and absent-work suggestions, including reviews against XI as a
   single reference queue. No selection by correctness or tuning.

Predict a net gain in correct calls with improvements in at least two
works on the primary present search. A smaller gain, a tie or a loss
weakens the claim. Stop on snapshot, split or BF-21 drift or after
these checks. Repeated rows and few works limit precision. Publish
aggregates and synthetic tests only. Leave the matcher unchanged.
