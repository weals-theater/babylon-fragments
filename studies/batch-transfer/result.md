# BF-24 · Eighteen more correct lines, with a precision loss in the mixed test

**23 December 2026 · [Plan](plan.md) · [Search](../../match.py) · [Comparison](../../batch_transfer.py)**

Across ten new works the default batch order covered **85 distinct
correct rows instead of 67**. It retained all 67 and gave **122 correct
calls in 131 reviews** in both orders (93.1%). Three works improved.
The primary prediction passed. The precision result depended on
which queries reached the cutoff. With some answers missing, coverage
rose from 78 to 80 and correct calls **fell from 103 to 102 in 122
reviews** (84.4% to 83.6%).

These counts measure recovery of known editorial locations.
No new attributions were made.

## What changed in the search

[Batch search](../../README.md#review-a-batch-of-line-searches) ranks a
single winning row for each qualifying query and reference work.
The comparison starts with two-sided context first, descending pair
score within each group and opaque IDs for ties. One top reading
with an exclusive pair must match both adjacent lines in order.
The default gives each **predicted** work and row one turn within
the confirmed group before that group's repeats. The unconfirmed
suffix and all scores stay fixed. Only the evaluator sees the
correct row. The single-query interface still ranks individual readings.

## Up to 20 reviews per new work

Arrows run from `--no-diversity` to the default. The confirmed column
counts all calls with two-sided support before truncation. Correct
calls per review were unchanged in every work with the answer present.

| Work | Queries | Suggested | Confirmed | Correct / reviewed | Distinct correct rows |
| --- | ---: | ---: | ---: | ---: | ---: |
| Elevation of Babylon | 20 | 7 | 0 | 4/7 | 2 → 2 |
| Adapa | 0 | 0 | 0 | — | — |
| Dialogue of Pessimism | 67 | 26 | 7 | 15/20 | 9 → 9 |
| Ox and Horse | 0 | 0 | 0 | — | — |
| Marduk’s Address to the Demons | 478 | 218 | 42 | 20/20 | 11 → 20 |
| Queen of Nippur | 82 | 44 | 10 | 19/20 | 11 → 11 |
| Ištar 2 | 8 | 4 | 0 | 4/4 | 2 → 2 |
| Syncretistic Hymn to Marduk | 115 | 83 | 20 | 20/20 | 11 → 11 |
| Syncretistic Hymn to Gula | 84 | 56 | 38 | 20/20 | 10 → 17 |
| Maqlû I | 471 | 290 | 24 | 20/20 | 11 → 13 |
| Total | 1,325 | 728 | 141 | 122/131 | 67 → 85 |

Exactly three works had more than 20 confirmed calls. Those were the
only queues in which a repeat could affect membership. The average
gain was 2.25 rows across eight works with suggestions. Half of the
18 extra rows came from the Address. Adapa and Ox and Horse had only
one retained provenance each.

## What could go wrong?

Of the 728 calls, 634 pointed to the correct row. **Three of 141
confirmed calls were wrong**, one in the Dialogue and two in the
Address. When we removed the answer for every query, six false
locations still had support on both sides. Two came from the Dialogue,
three from the Address and one from the Syncretistic Hymn to Gula.

The mixed mask withdrew the answer for 653 of 1,325 queries. In the
Address the baseline top 20 contained 20 correct calls covering 17
rows. Deferring repeats let a wrong confirmed location enter, giving
19 correct calls covering 19 rows. All 20 selected queries still had
their answer available in both orders. The error came from a competing
location, even with the answer present. The other works had no change
in top-20 membership. Across the panel, 14 reviewed calls in each
order came from searches with a missing row.

| New works | Suggested | Reviewed | Correct calls | Distinct correct rows |
| --- | ---: | ---: | ---: | ---: |
| Present, per work | 728 | 131 | 122 → 122 | 67 → 85 |
| Present, one global list | 728 | 20 | 20 → 20 | 10 → 20 |
| Mixed, per work | 499 | 122 | 103 → 102 | 78 → 80 |
| All answer rows missing | 251 | 101 | 0 → 0 | 0 → 0 |
| Only Gilgameš XI available | 74 | 20 | 0 → 0 | 0 → 0 |

There were 74 alerts in 1,325 absent-work searches (5.6%), none
confirmed. Reordering cannot prevent these alerts. In both negative
controls every suggestion is wrong by construction. A different
location can still be a genuine textual parallel.

## Separate check on new tablets of familiar works

With Tablet II of three earlier works, 502 queries produced 256 calls,
229 correct. All 61 confirmed calls were correct. Creation alone
gained rows. We masked 260 queries for the mixed comparison.

| Work | Queries | Suggested | Confirmed | Correct / reviewed | Distinct correct rows |
| --- | ---: | ---: | ---: | ---: | ---: |
| Creation II | 319 | 176 | 43 | 20/20 | 10 → 20 |
| Erra II | 45 | 10 | 0 | 6/10 | 3 → 3 |
| Righteous Sufferer II | 138 | 70 | 18 | 20/20 | 9 → 9 |
| Total | 502 | 256 | 61 | 46/50 | 22 → 32 |

In the global top 20 both orders had 20 correct calls, covering
10 and 20 rows respectively. The mixed lists had 40/47 correct,
covering 30 and 32 rows. Removing every answer row gave 68 alerts
and 33 reviews. XI alone gave 41 alerts in 502 searches (8.2%)
and 20 reviews. Neither negative control had two-sided support.
No originally covered correct row was lost in any fixed comparison.

## Sensitivity to equal scores

Each of the 100 additional orders uses the same opaque tie keys on
both sides of its comparison. The ranges show changes in counts.

| Panel and budget | Correct rows gained, net | Change in correct calls | Orders losing precision |
| --- | ---: | ---: | ---: |
| New, present per work | +15 to +19 | −1 to 0 | 25/100 |
| New, mixed per work | 0 to +3 | −3 to 0 | 96/100 |
| New, global | +10 | 0 | 0/100 |
| Later tablets, present per work | +10 to +11 | 0 | 0/100 |
| Later tablets, mixed per work | +2 | 0 | 0/100 |
| Later tablets, global | +10 to +11 | 0 | 0/100 |

The gain in the primary panel held under every tie order. Unchanged
precision did not. These tie orders reuse the same dependent readings. Only three works could change the
primary selection. A next check could test whether deferring repeats only within equal
scores protects correct calls when some answers are missing.

## Inputs and checks

We followed the [plan](plan.md) without tuning. See the [register](inputs.json)
and [source credits](../../SOURCES.md#bf-24--new-works-and-later-tablets).
The two hymns to Ištar and Gula have different catalogue entries from
the earlier Descent of Ištar and Bullussa-rabi’s Hymn to Gula.
We inspected display metadata for overlapping museum records and
possible joins. The split holds out the entire recorded provenance.
Different editions can share editorial decisions, and sigla can recur
across tablets, including Erra. We cannot exclude every unrecorded link.

| Screen, first applicable exclusion | New | Later tablets |
| --- | ---: | ---: |
| Library witnesses before exclusions | 139 | 50 |
| Reading records of all types | 5,102 | 1,989 |
| Non-Library | 296 | 234 |
| Excluded witnesses’ records | 97 | 78 |
| Omitted words | 19 | 16 |
| Fewer than two visible pair types | 2,244 | 833 |
| Spanning breaks | 146 | 90 |
| Eligible centers | 2,300 | 738 |
| No outside counterpart | 975 | 236 |
| Queries | 1,325 | 502 |
| Distinct query rows | 426 | 166 |

Before scoring, we checked that plain readings split at allowed
joiners and that damage, editorial restoration and nonwords left
boundaries. One-pair lines can contribute context. No missing line
can be skipped. Removing a row also removes it from reference context.
XI supplies 506 strict centers. Each eligible query runs against
three pools, for 5,481 searches. The mixed arm selects one of the first
two by the fixed mask. The global lists pool before applying the budget.

The comparison checks full batch orders against BF-21 through BF-23
for each work. We also replayed the 5,652 earlier searches through
the batch interface. A separate implementation using direct pair
intersections reproduced the new counts and tie ranges. It shares
the displays and literal-word screen. Specialist review remains
necessary for any proposed identification.

## Reproduce

Use Python 3.9 or newer and curl. We used CPython 3.14.6. All 202
tests, README examples and previous study checks passed. Keep downloads
outside Git. A changed display digest requires the original snapshot.

```sh
set -eu
folder=$(mktemp -d)
base=https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw
curl -fsSL --compressed "$base/Standard_Babylonian_XI.json" -o "$folder/XI.json"
python - "$folder" <<'PY'
import json, pathlib, subprocess, sys
folder = pathlib.Path(sys.argv[1])
register = pathlib.Path("studies/batch-transfer/inputs.json")
for key, meta in json.loads(register.read_text(encoding="utf-8")).items():
    subprocess.run(["curl", "-fsSL", "--compressed", meta["url"],
                    "-o", str(folder / (key + ".json"))], check=True)
PY
python match.py
python match.py --minimum 3
python match.py review-example.json
python match.py review-example.json --no-review
python match.py batch-example.json --limit 2
python match.py batch-example.json --limit 2 --no-diversity
python -m unittest discover -s tests -v
python batch_transfer.py "$folder"
```
