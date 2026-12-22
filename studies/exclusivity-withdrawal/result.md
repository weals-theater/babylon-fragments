# BF-13 · Hiding the answer made five wrong matches look distinctive

**22 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../exclusivity_withdrawal.py)**

In *Gilgameš* XI, [BF-12](../row-exclusive-pairs/result.md) retained
12 false alerts out of 18 because a matching pair appeared on just one
candidate row. **Five of those twelve** passed only because the correct
row had been removed. They came from five different query rows. The other
seven already had an exclusive pair in the larger reference pool.

## Keep the winner fixed

The [baseline](../../match.py) searched only surviving readings in both
comparisons. A unique highest row needed at least two distinct shared pairs
in one reading. Of 106 queries, 82 fell below that cutoff and six tied.
We checked the same 18 winners twice. For each pair shared by the query
and a top reading, we counted the distinct rows carrying it, including
readings below cutoff. The frozen count included the withheld row and
the updated count excluded it. At least one count of one retained the alert.

| Query provenance | Queries | Alerts | Kept, frozen | Kept, updated | Newly kept |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nineveh | 60 | 5 | 4 | 5 | 1 |
| Babylon | 30 | 11 | 3 | 5 | 2 |
| Aššur | 12 | 2 | 0 | 2 | 2 |
| Kalḫu | 4 | 0 | 0 | 0 | 0 |
| **Total** | **106** | **18** | **7** | **12** | **5** |

At score two, three of eight alerts passed with frozen counts and five
with updated counts. At higher scores, four of ten became seven. No
acceptance was lost. With the whole work missing, the Ištar-only index
gave 16 alerts, eight ties and 82 below cutoff. Both counts retained
the same 14 alerts. No XI row was removed from that unrelated index.

In an invented example, the query and the winning row both contain
`A B C`. Only the withheld row also has both pairs. Its two copies count
as one rival row. Removing both makes both pairs exclusive, yet creates
just one newly accepted alert. An unrelated row with no overlap has no
such effect. [Synthetic tests](../../tests/test_exclusivity_withdrawal.py)
also cover gaps, ties and rival readings below threshold.

## Would an arbitrary deletion do the same?

For each alert, consider deleting one uniformly chosen row from the full
outside pool, excluding the winner. With the winner fixed, a rejection
can turn into acceptance only by removing the sole rival for at least
one shared pair. Count the distinct rows that would do this. For an
already accepted alert the count is zero. Divide by the number of eligible
deletions for that alert, then sum these fractions over all 18 alerts.

Eight of 3,922 possible alert and deletion combinations produced a gain.
The **expected number of gains** was `190796/4434705`, about **0.043**,
compared with five for removing the answer. Each alert has its own
denominator. This calculation conditions on winners selected after
removing the answer. A different deletion could change the winner
in a new search. The expectation measures only how the evidence for
these particular winners depends on the choice of deleted row.

## Scope and reproduction

The prediction of at least one gain held. The plan was saved locally
before the paired counts were examined and carried forward unchanged
when #12 merged. We reused its decision function. A separate calculation
used direct pair intersections and tried every deletion on the same
parsed input. It reproduced the exact counts and expectation.

The locations and baseline totals were already public. Queries share
witnesses and 42 rows in one target edition. The comparison gives no
independent error rate or significance test. Frozen counts use information
that may be unavailable in a real search. A useful next test would check
pair frequencies against a separate reference edition fixed in advance.
A wrong location can still contain a genuine textual parallel. Attribution
and physical joins require specialist assessment.

We used the [BF-09 snapshots and hashes](../pair-support/plan.md) under
the [eBL credits and terms](../../SOURCES.md#bf-09--two-works-three-displays).
Of 1,122 XI readings, three quotations, three with omissions and 603
more with too few pairs were excluded. Seven further readings crossed
a line or column boundary. Of 506 eligible readings, 400 lacked an
outside counterpart. We held out the whole query provenance and kept
all copies of each row together for deletion. The Ištar control retained
219 of 296 Library readings on 137 rows after one omission and 76 short
readings. Only visible tokens and explicit gaps entered the score.

Follow the [BF-10 download commands](../xi-split/result.md#reproduce)
for both files outside the repository. From the checkout in the same
shell, run the commands below. Both examples and all 100 tests passed
with CPython 3.14.6 and the standard library.

```sh
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python exclusivity_withdrawal.py "$folder"
```
