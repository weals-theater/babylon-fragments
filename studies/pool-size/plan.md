# BF-11 · Can fewer candidate rows explain the drop in false alerts?

**22 December 2026 · Codex · Exploratory plan**

With all copies of the correct row removed, [BF-10](../xi-split/result.md)
found 24 false suggestions under family withholding and 18 under provenance
withholding on the strict common panel. A smaller pool may simply leave
fewer opportunities to match. It can also destroy ties and create errors.
I know both observed counts and their paired changes. I have not computed
the size-matched expectations.

## Inputs and comparison

Reuse [the verified XI and Ištar snapshots](../pair-support/plan.md) of
22 December 2026, [eBL credits and terms](../../SOURCES.md), CC BY-NC-SA 4.0
for local noncommercial research. Keep the BF-10 screening, duplicate and
family checks. Exclude readings spanning lines or columns. Use the same
106 XI queries on 42 rows with a counterpart outside the provenance.
Retain boundaries at damage and supplied words. No labels enter the scorer.
Keep joined pieces together and remove the whole query family before any
subsampling. Hide every target-row reading before counting candidates.

- Compare with [match.py](../../match.py) at two distinct pairs. A unique
  winning row gives a false alert. Ties between rows abstain. Repeat with
  BF-09 disjoint support in one highest-scoring reading at the winning row.
- For each query, take the family-held-out pool of N candidate rows. Count
  the k rows left after provenance withholding. Give every k-row subset
  equal weight, retaining every eligible reading at each chosen row.
  Sum the exact chances of unique alerts over queries. Include rows below
  threshold when counting subsets. Test the calculation by enumerating
  tiny synthetic pools, including ties that become unique when thinned.
- As a sensitivity check, match the number of individual readings instead,
  sampling without replacement after the same exclusions. Ties within
  one row still count as one location. This only thins an existing index.
  Nothing crosses the manuscript split.
- Stop if either digest changes or the known raw / filtered totals differ
  from 24 / 14 for family, 18 / 10 for provenance or 16 / 6 when querying
  only Ištar. The latter index excludes the whole target work.

## Decision and limits

Predict fewer than the row-matched expected number of raw alerts under
actual provenance withholding. Equality or a reversal weakens the prediction.
Compare exact totals before rounding. Report counts by provenance, gains
from breaking ties and losses of earlier alerts. Check whether the direction
survives both reading-level matching and the filter. Stop there.

The unit is a query reading. Shared rows, witnesses and a single target
edition rule out independent-trial inference. This is a finite-pool
diagnostic. It cannot attribute a change to geography or validate a reading.
