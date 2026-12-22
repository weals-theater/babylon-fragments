# BF-17 · A narrower check for weak two-pair matches

**22 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../weak_pair_veto.py)**

Requiring two warning signs together removed **44 of 191 false alerts
caused by deleting the correct row** (23.0%). When the answer was
available, it lost **50 of 905 correct suggestions** (5.5%) and removed
11 of 91 wrong ones. Both pooled predictions held. Losses exceeded 10%
on two individual works.

The more cautious overlap variant removed **40 of 191** (20.9%) and
lost **34 of 905** (3.8%). On this panel, it merits a review flag. In
a separate test on Gilgameš XII, it missed both affected alerts and
lost one of just five correct suggestions. We left the matcher unchanged.

## Rules a reviewer can apply

Start with the [BF-15 rule](../withdrawal-across-works/result.md). The
unique winning row must have a top reading with at least one matching
pair found on no other searchable row. Keep each reading separate.
The **primary veto** applies only when both conditions hold.

1. The winning score is exactly two distinct shared pairs.
2. The query and every qualifying top reading have at least five distinct
   visible pairs each. The two matches cover less than half of each side.

For example, in the invented query `A B C D E F` and candidate
`A B C X Y Z`, both matches depend on the middle sign `B`. Each side has
five pair types. With a rival `D E X`, the winner leads by only one.
The primary veto and all three more cautious variants reject this case.
Removing the rival protects the suggestion under the close-race variant.

Each variant requires the primary conditions and an additional warning.

- **Close race** requires a one-point lead over a different row, counting
  rivals below the usual two-pair cutoff.
- **Overlap** requires that no qualifying top reading supplies two distinct
  shared pairs, one exclusive, with disjoint occurrences in both texts.
  All occurrences count. Any qualifying reading with separate support
  protects the row.
- **Both** requires both additional warnings.

## What each rule removes

All figures are relative to the same exclusivity rule. The 191 affected
alerts are part of the 327 retained alerts with the correct row missing.
The other 136 already had an exclusive pair before deletion. The last
column counts queries where the veto suppressed the affected alert and
kept that query's correct suggestion when its answer was available.

| Veto | Affected / 191 | Other / 136 | All / 327 | Correct lost / 905 | Wrong removed / 91 | Missing work / 121 | Paired successes / 85 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Primary | 44 | 32 | 76 | 50 | 11 | 47 | 31 |
| Close race | 36 | 30 | 66 | 36 | 10 | 45 | 28 |
| Overlap | 40 | 27 | 67 | 34 | 9 | 39 | 28 |
| Both | 33 | 25 | 58 | 25 | 8 | 37 | 25 |

All four preserved the 85 correct suggestions previously available on
affected queries. A restored correct winner must outscore a wrong row
already scoring at least two. A veto limited to score two cannot reject
that correct winner. It can still reject correct answers on other queries.

The overlap variant leaves **151 affected alerts** and 260 alerts overall
with the row missing. With the answer available it leaves 871 correct and
82 wrong suggestions. These are different searches. The share of missing
answers in a live search is unknown, so the counts alone cannot determine
whether automatic rejection would save more work than it costs.

## Work-level variation

Each cell gives **affected alerts removed / correct suggestions lost**
as two counts. The first two numeric columns give their respective
denominators. A dash means no eligible comparison.

| Work | Affected | Correct | Primary | Close race | Overlap | Both |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Creation I | 39 | 267 | 3 / 3 | 3 / 3 | 3 / 2 | 3 / 2 |
| Erra I | 18 | 81 | 3 / 9 | 2 / 7 | 3 / 5 | 2 / 4 |
| Descent of Ištar | 3 | 36 | 1 / 2 | 0 / 1 | 1 / 1 | 0 / 0 |
| Theodicy | 2 | 12 | 1 / 0 | 1 / 0 | 1 / 0 | 1 / 0 |
| Righteous Sufferer I | 54 | 188 | 18 / 16 | 16 / 11 | 14 / 9 | 13 / 7 |
| Counsels of Wisdom | 3 | 42 | 1 / 1 | 1 / 1 | 1 / 1 | 1 / 1 |
| Prayer to Šamaš | 17 | 75 | 2 / 8 | 0 / 5 | 2 / 7 | 0 / 4 |
| Prayer to Nabû | 0 | 0 | — | — | — | — |
| Hymn to Gula | 55 | 204 | 15 / 11 | 13 / 8 | 15 / 9 | 13 / 7 |

The primary rule exceeded 10% correct losses in Erra and Šamaš. No
other variant exceeded 10% in these eight informative works. At 5% the
primary, close-race, overlap and combined variants exceeded the limit
in five, three, two and one works respectively. Even the combined rule
lost 4/75 correct calls in Šamaš without removing an affected alert there.
Righteous Sufferer and Gula account for 29 of the overlap rule's 40
affected removals. The pooled result depends heavily on the mix of texts.

## Gilgameš as a separate challenge

We kept XI and XII out of the pooled figures. These two tablets belong to
one previously studied work. The control here searches only the earlier
219 Ištar readings. The table gives counts removed in each search.

| Tablet and rule | Affected | All missing row | Correct | Wrong | Missing work | Paired successes |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| XI primary | 1/5 | 1/12 | 2/54 | 0/5 | 6/14 | 1/3 |
| XI close race | 1/5 | 1/12 | 1/54 | 0/5 | 6/14 | 1/3 |
| XI overlap | 1/5 | 1/12 | 0/54 | 0/5 | 5/14 | 1/3 |
| XI both | 1/5 | 1/12 | 0/54 | 0/5 | 5/14 | 1/3 |
| XII primary | 0/2 | 0/9 | 1/5 | 0/7 | 0/1 | — |
| XII close race | 0/2 | 0/9 | 0/5 | 0/7 | 0/1 | — |
| XII overlap | 0/2 | 0/9 | 1/5 | 0/7 | 0/1 | — |
| XII both | 0/2 | 0/9 | 0/5 | 0/7 | 0/1 | — |

XI retained 506 of 1,122 readings after three non-Library records,
three omissions, 603 short readings and seven further spanning readings.
Of these, 106 had an outside counterpart. XII retained 137 of 252 after
two non-Library records, 104 short readings and nine further spanning
readings. Only 37 had an outside counterpart under the strict provenance
split. Neither affected XII query had a correct suggestion to preserve.

## Scope and reproduction

We reused the [same nine displays and exclusions](../withdrawal-across-works/result.md#inputs-and-exclusions).
Whole provenances stayed together. Of 2,607 eligible readings, 723 lacked
an outside counterpart. We tested 1,884 queries, using only the 506 XI
readings in the missing-work search. Rejected items remained gaps.
The evaluator alone used the answer and the withdrawn readings. We
followed the fixed plan after seeing [BF-16](../false-alert-cost/result.md).
A separate implementation intersected pair sets directly and reproduced
all four comparisons on all nine displays and both tablets.

Rows and witnesses recur. No new blinded labels were available. A fresh
test should measure both the workload saved and the cost of lost correct
suggestions on independently labelled works. Only specialist review can
establish whether a different location preserves a textual parallel.

Follow the [BF-15 download commands](../withdrawal-across-works/result.md#limits-and-reproduction)
for the nine displays and XI, then add [the BF-09 XII file](../pair-support/plan.md)
in the same shell. Observe the [source terms](../../SOURCES.md). Both
examples and 132 tests passed with CPython 3.14.6.

```sh
curl -fsSL --compressed "$base/Standard_Babylonian_XII.json" -o "$folder/XII.json"
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python weak_pair_veto.py "$folder"
```
