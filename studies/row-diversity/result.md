# BF-23 · Deferring confirmed repeats recovered 28 more lines

**22 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../row_diversity.py)**

With up to 20 reviews per work, the number of distinct correctly
located lines rose from **81 to 109**. All 81 original lines stayed
in view. Precision held at **151 correct calls in 154 reviews (98.1%)**.
In a single global top 20, coverage doubled from **10 to 20** different
lines with **20 correct calls** in both orders. These are known editorial
locations. This test makes no new attributions.

## Which repeats moved?

Start with the [BF-22 priority list](../top-twenty/result.md). One
qualifying reading must match the query on both adjacent numbered
lines to count as confirmed. Within that group, take the first call
for each **proposed reference work and row**. Then return to the
group's repeats in their original order. Keep the unconfirmed suffix
intact. The same row number in another work is a different location.
Only the evaluator sees the correct answer.

For example, three confirmed calls pointing to rows A, A and B followed
by an unconfirmed call for C become A, B, A, C. A two-slot review now
covers A and B. A third slot still goes to the confirmed repeat. This
invented example illustrates the rule. All 996 real suggestions remain
available and the matcher is unchanged.

## Coverage by work

Arrows compare the original priority order with deferring confirmed
repeats. Correct calls and review counts stayed fixed in every work
in both panels. The mixed panel uses [BF-22's fixed assignment](../top-twenty/plan.md)
with the correct row removed for 946 of 1,884 queries.

| Work | Correct / reviewed | Distinct lines | Mixed correct / reviewed | Mixed distinct lines |
| --- | ---: | ---: | ---: | ---: |
| Creation I | 20/20 | 10 → 20 | 20/20 | 14 → 20 |
| Erra I | 20/20 | 11 → 11 | 19/20 | 12 → 12 |
| Descent of Ištar | 20/20 | 11 → 11 | 17/20 | 12 → 12 |
| Theodicy | 12/14 | 6 → 6 | 6/10 | 5 → 5 |
| Righteous Sufferer I | 20/20 | 10 → 20 | 20/20 | 14 → 20 |
| Counsels of Wisdom | 20/20 | 11 → 11 | 17/20 | 13 → 13 |
| Prayer to Šamaš | 19/20 | 10 → 10 | 15/20 | 11 → 11 |
| Prayer to Nabû | — | — | — | — |
| Hymn to Gula | 20/20 | 12 → 20 | 20/20 | 15 → 20 |
| Total | 151/154 | 81 → 109 | 134/150 | 96 → 113 |

The primary result exceeded the planned ten-line gain. Three works
improved. The mixed panel gained 17 different correct lines and lost
none. Where all confirmed calls already fit, this rule can only change
their order. Nabû had no eligible queries.

## What happens with limits across the whole queue?

A hard limit skips excess calls on each proposed row, continuing down
the list while eligible calls remain. Filling vacancies then takes
deferred calls in their original order. Each comparison uses an uncapped
prefix of **the same length in each work**. The last two columns count
correct lines gained and lost relative to that matched prefix.

| Panel and rule | Reviews | Correct before → after | Lines before → after | Gained | Lost |
| --- | ---: | ---: | ---: | ---: | ---: |
| Present, confirmed repeats last within group | 154 | 151 → 151 | 81 → 109 | 28 | 0 |
| Present, hard limit one | 147 | 146 → 137 | 79 → 137 | 59 | 1 |
| Present, one then fill | 154 | 151 → 144 | 81 → 137 | 57 | 1 |
| Present, limit two | 154 | 151 → 151 | 81 → 83 | 2 | 0 |
| Mixed, confirmed repeats last within group | 150 | 134 → 134 | 96 → 113 | 17 | 0 |
| Mixed, hard limit one | 139 | 126 → 122 | 92 → 122 | 30 | 0 |
| Mixed, one then fill | 150 | 134 → 130 | 96 → 122 | 26 | 0 |
| Mixed, limit two | 150 | 134 → 134 | 96 → 96 | 0 | 0 |

A hard limit of one left seven additional slots empty with the answer
present and eleven in the mixed panel. Filling those slots still cost
seven correct calls in the present panel. Erra lost two, Ištar one,
Counsels two and Šamaš two. Šamaš also lost one previously correct row.
A wrong suggestion can take a row's first slot ahead of a correct one.
In the mixed test Erra lost three correct calls and Counsels one.
A limit of two needed no extra filling in either panel.

Globally, one call per row also gave 20 distinct lines, while two per
row gave 11. All global orders returned 20 correct calls. With every
answer row removed, the original queues gave 117 reviews of 327 false
suggestions. A hard limit of one gave 116 reviews, all other versions
117. When the entire work was absent, every version of the single XI
queue gave 20 reviews of 121 false suggestions. Changing the order
cannot turn an absent answer into a correct call.

## Equal scores and uncertainty

We paired each of 100 additional shared tie orders with its own BF-22
baseline, keeping the masks fixed. Ranges show the observed changes
in distinct correct lines and correct calls at equal budgets.

| Panel | Confirmed repeats deferred | One then fill | Two then fill |
| --- | ---: | ---: | ---: |
| Present | +28 to +29 lines, 0 calls | +53 to +62 lines, −9 to −1 calls | +1 to +4 lines, −1 to +1 calls |
| Mixed | +11 to +17 lines, 0 calls | +18 to +29 lines, −9 to 0 calls | 0 to +3 lines, −2 to +1 calls |
| Global | +8 to +10 lines, 0 calls | +8 to +10 lines, 0 calls | 0 to +1 lines, 0 calls |

The unchanged precision of the primary rule follows from a known
feature of this panel. [BF-21](../two-sided-context/result.md) found
no confirmed errors, and only confirmed calls can replace one another
under this rule. A new text with a confirmed error could lose precision.
The tie ranges describe ordering sensitivity on these same readings.
A useful next test would freeze the rule on independently labeled
works with confirmed mistakes. Specialist review remains necessary.

## Reproduction

We followed the plan using the [nine pinned displays](../withdrawal-across-works/inputs.json),
[strict XI control](../pair-support/plan.md) and [eBL terms](../../SOURCES.md).
The [BF-15 screen](../withdrawal-across-works/result.md) kept 2,607 of
6,618 readings. Of those, 1,884 on 630 rows had outside counterparts.
We reused the 5,652 central searches, provenance split, witness
exclusions, literal boundaries and numbering checks. Withdrawn rows
could not supply context. The predicted location is retained locally
for grouping. Only aggregate measurements are exported.

A separate enumeration of pair sets and repeat limits reproduced the
work-level, pooled, global and negative-control counts and the paired
tie ranges. Both calculations shared the editions and literal screens.
Use CPython 3.9 or newer and curl from the repository root. The README
examples, 189 tests and earlier reports passed on CPython 3.14.6. Keep
downloads outside Git. Stop on changed hashes or register order.

```sh
set -eu
folder=$(mktemp -d)
base=https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw
curl -fsSL --compressed "$base/Standard_Babylonian_XI.json" -o "$folder/XI.json"
python - "$folder" <<'PY'
import json, pathlib, subprocess, sys
folder = pathlib.Path(sys.argv[1])
panel = pathlib.Path("studies/withdrawal-across-works/inputs.json")
for key, meta in json.loads(panel.read_text(encoding="utf-8")).items():
    subprocess.run(["curl", "-fsSL", "--compressed", meta["url"],
                    "-o", str(folder / (key + ".json"))], check=True)
PY
python match.py
python match.py --minimum 3
python match.py review-example.json
python match.py review-example.json --no-review
python -m unittest discover -s tests -v
python row_diversity.py "$folder"
```
