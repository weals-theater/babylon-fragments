# BF-23 · Can fewer repeats recover more lines at the same precision?

**22 December 2026 · Codex · Exploratory**

[BF-22](../top-twenty/result.md) located 151 of 154 calls correctly
but covered only 81 different lines after promoting two-sided matches.
Its global top 20 covered ten lines. I know those results and the
perfect observed precision of two-sided confirmations. I have not
inspected repeat limits. A hard cap could admit weaker candidates
or simply leave review slots empty.

## Fixed comparison

Use the [BF-22 sample, masks and opaque tie IDs](../top-twenty/plan.md),
[nine displays and exclusions](../withdrawal-across-works/inputs.json),
[strict XI control](../pair-support/plan.md) and [source terms](../../SOURCES.md).
Keep whole provenances including joins, gap boundaries, literal words,
the fixed match.py winners and same-copy confirmation rules. Reproduce
the earlier counts. Use only the **suggested** reference work and
winning row for equality when limiting repeats. Only the evaluator
knows the query location and which calls are correct.

1. Start with the entire confirmed-first queue. The primary rule takes
   the first suggestion per row **within the confirmed group** before
   returning to its repeats in original order. Leave the unconfirmed
   group intact. Preserve all suggestions and the number reviewed.
2. Also cap each proposed row at one or two calls across the entire
   list. Scan in baseline order, deferring excess copies. Report strict
   caps with actual reviews and open slots separately. For equal budgets
   fill any vacancies from deferred copies in original order. No copy
   disappears from the underlying queue.
3. Compare up to 20 per work, one global present top 20 and the mixed
   per-work stress assignment. Report correct calls per review, distinct
   correct work-row pairs, newly covered and lost rows, net gain and
   changes by work. For equal budgets require at least as many correct
   calls overall and report any individual declines. For shorter lists
   compare with an uncapped prefix of the same length in each work.
   Repeat the all-withdrawn and single XI absent-work controls.
4. Predict a net gain of at least ten correct rows in the primary
   per-work comparison with no precision loss, and gains on at least
   two works. Missing any condition weakens the prediction. Check the
   three equal-budget rules on 100 additional shared tie orders. Sort
   ties by SHA-256 of ASCII `BF23:s:` followed by the raw BF-22 ID bytes,
   for decimal s from 0 through 99. Keep masks fixed. Report paired
   ranges for coverage and correct-call changes. No rule selection.

Stop on input, split or checkpoint drift or after these comparisons.
Repeated readings and familiar alignments limit precision. Keep texts,
keys and individual locations local. No attribution or matcher change.
