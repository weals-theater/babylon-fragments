# BF-16 · Which false alerts can we reject without losing the right line?

**22 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../false_alert_cost.py)**

**None of eight extra rules kept losses below 10% across the full panel.**
Requiring three shared pairs or at least half the query removed 67 of
the 191 alerts caused by deletion (35.1%) and lost 108 of 905 correct
locations (11.9%). Requiring two pairs at separate positions, including
an exclusive pair, removed 117 of 191 (61.3%) and lost 275 of 905
(30.4%). These costs favor flagging uncertain suggestions for review
before discarding them automatically.

## Three searches for each of 1,884 queries

We used the [BF-15 displays and exclusions](../withdrawal-across-works/result.md#inputs-and-exclusions).
With the answer available, the [baseline](../../match.py) located 963
readings correctly and 126 incorrectly. Requiring one matching pair
exclusive to the winning row left **905 correct and 91 wrong**. All
additional costs below start there. We kept one unique highest row at
two or more distinct shared pairs in a single reading. Ties abstained.

With every copy of the answer row missing, 400 baseline alerts fell to
**327** after the exclusivity check. Of these, 191 passed only because
the missing row had been their last rival for each exclusive pair.
The other 136 already had an exclusive pair. With the whole work missing,
189 baseline alerts against Gilgameš XI fell to **121**.

The table counts **removals** relative to the exclusivity rule. The first
two columns sum to the third. The three searches are separate scenarios.
Adding their error counts would double-count queries.

| Extra requirement | Removed / 191 | Removed / 136 | Removed / 327 | Correct lost / 905 | Wrong removed / 91 | XI removed / 121 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Half the query | 103 | 71 | 174 | 261 | 34 | 78 |
| Third of the query | 53 | 44 | 97 | 102 | 14 | 56 |
| Half of either reading | 56 | 40 | 96 | 97 | 13 | 54 |
| Three or half the query | 67 | 48 | 115 | 108 | 19 | 66 |
| Three pairs | 117 | 87 | 204 | 286 | 52 | 98 |
| Lead of two | 87 | 75 | 162 | 227 | 58 | 94 |
| Two exclusive pairs | 66 | 62 | 128 | 248 | 50 | 85 |
| Separate positions | 117 | 87 | 204 | 275 | 58 | 88 |

Coverage uses distinct visible pair types. One top reading has to supply
both the exclusive evidence and the additional requirement. Even one-pair
rivals can prevent exclusivity or reduce the lead. For separate positions,
the same two distinct pair types must have disjoint occurrences in each
reading. One of them must be exclusive. We never promoted a runner-up.

## Can the same query keep its correct answer?

Of the 191 affected queries, 85 had a correct suggestion under the
exclusivity rule when the answer was present. The rest cannot lose a
previously correct suggestion in this comparison. A paired success means
suppressing the false alert while preserving that query's correct answer.

| Extra requirement | Correct lost / 85 | Paired successes / 85 |
| --- | ---: | ---: |
| Half the query | 12 | 51 |
| Third of the query | 4 | 37 |
| Half of either reading | 2 | 36 |
| Three or half the query | 0 | 42 |
| Three pairs | 0 | 53 |
| Lead of two | 26 | 39 |
| Two exclusive pairs | 32 | 23 |
| Separate positions | 0 | 52 |

There is a structural reason why the three-pair requirement loses none
of these 85. Restoring the answer leaves the old wrong row in the search
with at least two points. A unique correct winner must beat it with
at least three. This protection does not extend to the other queries.
There, the same rule lost 286 correct locations.

## Primary comparison by work

Half-query coverage removed a larger fraction of deletion-induced alerts
(103/191, 53.9%) than of correct locations (261/905, 28.8%). The direction
held in all eight informative works. Nevertheless the primary rule lost
23 correct Ištar suggestions to remove two of the three affected alerts.
In Creation I, 26 of 39 affected alerts survived the rule.

| Work | Induced removed | Correct lost |
| --- | ---: | ---: |
| Creation I | 13/39 | 41/267 |
| Erra I | 10/18 | 25/81 |
| Descent of Ištar | 2/3 | 23/36 |
| Theodicy | 1/2 | 3/12 |
| Righteous Sufferer I | 35/54 | 64/188 |
| Counsels of Wisdom | 2/3 | 13/42 |
| Prayer to Šamaš | 8/17 | 33/75 |
| Prayer to Nabû | — | — |
| Hymn to Gula | 32/55 | 59/204 |

## Do training loss limits transfer?

We held each work out once. On the others we chose the rule that
rejected the most induced alerts within the planned loss limit. Ties
favored fewer correct losses, then the fixed order in the plan. These
illustrative loss limits apply to training only.

- **5%** selected the unchanged exclusivity rule in every fold.
- **10%** selected half of either reading for Ištar, Righteous Sufferer
  and the Prayer to Šamaš. Each exceeded the limit on its own held-out
  queries, losing 12/36, 33/188 and 15/75 correct locations respectively.
  Other folds kept the original rule. Overall, 27/191 induced alerts,
  42/327 missing-row alerts, 6/91 present errors and 12/121 missing-work
  alerts disappeared. We lost 60/905 correct locations (6.6%). The pooled
  loss masks three breaches among eight informative works.

## Limits and reproduction

We followed the [fixed plan](plan.md). Prior aggregate results and public
editorial locations were known. We reused 2,607 eligible readings from
nine displays. Of these, 723 lacked an outside counterpart. All three
Nabû witnesses shared one provenance. Each query held out its whole
provenance. Rejected words and nonwords remained gaps. Each filter saw
only searchable readings. We used the omitted readings solely to label
decisions after ranking. No rule can know whether the correct row is missing.

These queries share 630 display rows and related witnesses. Small counts
and uneven representation limit generalization. One work supplied only two
affected alerts. A wrong location could preserve a genuine textual parallel.
A separate calculation used direct pair intersections on the same screened
editions and agreed on the results by work, rule and held-out selection.
Independent labels and specialist assessment are still needed. A further
check could veto only weak two-pair matches when two warning signs agree.

Use the [BF-15 download commands](../withdrawal-across-works/result.md#limits-and-reproduction)
and [source terms](../../SOURCES.md#bf-15--nine-works-beyond-gilgameš).
From the same shell run the commands below. Both examples and all 124
tests passed on CPython 3.14.6. The program reports retained counts for
each work. Subtract them from the corresponding exclusive counts to
recover the removals above.

```sh
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python false_alert_cost.py "$folder"
```
