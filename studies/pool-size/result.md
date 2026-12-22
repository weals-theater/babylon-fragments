# BF-11 · How many false alerts disappear just by shrinking the search?

**22 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../pool_size.py)**

Removing all witnesses from the query’s provenance left **18 false
alerts**. Simply reducing the search to the same number of randomly
chosen rows gave **19.48 expected alerts**, down from 24. Matching the
number of readings instead gave 18.80. The observed count was lower in
both comparisons, as predicted. Most of the six-alert decline also
appears in the size controls. These data give little reason to credit
the difference to provenance itself.

## Same 106 queries, correct row absent

The baseline gives a suggestion when a single row wins at two or more
distinct shared pairs. The [BF-09 filter](../pair-support/result.md)
requires disjoint sign positions in one winning reading and the query.
Gains and losses below refer to baseline alerts relative to the first row.
Fractional counts are exact expectations rounded to two decimals.

| Reference pool | Alerts | After filter | New alerts | Alerts lost |
| --- | ---: | ---: | ---: | ---: |
| Outside the family | 24 | 14 | — | — |
| Uniform subset matching row count | 19.48 | 10.85 | 3.30 | 7.82 |
| Uniform subset matching reading count | 18.80 | 10.63 | 3.16 | 8.35 |
| Outside the provenance | 18 | 10 | 3 | 9 |

A smaller pool can turn a tie into a false suggestion. In an invented
case, two different rows each score two and one row scores zero. The full
pool abstains. Of the three possible two-row subsets, two have a unique
winner. On the real display the provenance split removed nine earlier
alerts and created three by breaking ties.

| Query provenance | Queries | Family | Expected by rows | Expected by readings | Provenance |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nineveh | 60 | 11 | 6.47 | 5.78 | 5 |
| Babylon | 30 | 11 | 11.00 | 11.00 | 11 |
| Aššur | 12 | 2 | 2.01 | 2.03 | 2 |
| Kalḫu | 4 | 0 | 0.00 | 0.00 | 0 |

All three new alerts and all nine losses came from Nineveh. With the
whole work missing, the fixed 219-reading Ištar pool reproduced the
[BF-10](../xi-split/result.md) control of 16 alerts, six after filtering.

## How the expectation was calculated

We retained the strict BF-10 screen. From 1,122 XI readings we excluded
three quotations, three readings with omissions, 14 spanning a break or
column, six empty readings and 590 others with fewer than two distinct
pairs. Of the remaining 506, 400 lacked a counterpart outside their
provenance. The same 106 queries span 42 display rows. We checked the
pinned inputs, museum stems and sample boundaries before scoring. Only
visible tokens and explicit gaps enter [match.rank](../../match.py).

For each query, first remove its whole family and every target-row
reading. Let N count the remaining distinct rows and k the rows left
after also excluding the query’s provenance. Draw k rows uniformly
without replacement, keeping all their readings. Score each row by its
best reading. Below-threshold rows remain in the draw. We separately
repeat the calculation using individual readings as the units of the draw.
Neither comparison moves any record across the manuscript split.

At a possible winning score, let L count units with lower scores, c the
units at this score on one row, and d the supported units among those c.
Of the `C(N,k)` subsets, `C(L+c,k) − C(L,k)` give this row a unique win
at this score. For a supported win subtract `C(L+c−d,k)` instead of
`C(L,k)`. Sum over rows and scores of at least two. Then sum the exact
fractions over queries. No random seed or independence assumption is
needed to compute this mean.

## Limits and reproduction

The baseline outcomes were known. We compared the exact totals before
rounding, with no change to the rules in the plan. This expectation
describes a particular sampling rule. It does not estimate a confidence
interval or a geographic effect. Rows share witnesses and the difference
is concentrated in one provenance. A next check could preserve manuscript
blocks when thinning a fresh edition.

Codex implemented the comparison. A second calculation separately scored
the same parsed input and enumerated subsets of all above-threshold items,
weighting completions by the number of available non-hits. It reproduced
all four expected totals. There has been no fresh-corpus replication or
philological assessment. No reading, attribution or join is proposed.

Use the [BF-10 download commands](../xi-split/result.md#reproduce) for
`XI.json` and `ishtar.json` outside the checkout. In that shell, from the
repository root, run the commands below. The same [source credits and
terms](../../SOURCES.md#bf-09--two-works-three-displays) apply. CPython
3.14.6 passed both examples and all 43 tests, including exhaustive checks
of every subset size in a synthetic pool.

```sh
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python pool_size.py "$folder"
```
