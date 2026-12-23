# BF-28 · Four more correct rows at three points, with the same mixed risk

**23 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../three_points.py)**

With up to 20 reviews per work and the answer available, three points
covered **79 distinct correct rows** on the ten-work panel. Four
correct repeats left the two-point lists and four correct calls for
new rows took their places. We lost **zero correct calls on balance**
and kept all 75 rows. Precision stayed at **122/131 (93.1%)**.

With some answers withdrawn, two and three points selected exactly
the same calls. Both covered **79 rows at 103/122 correct (84.4%)**
with the fixed tie order. Both lost one correct call against score
order in 50 of 100 alternate orders. The coverage prediction passed.
The predicted additional mixed loss from raising the limit failed.

## How we counted

[Batch search](../../README.md#review-a-batch-of-line-searches) promotes
calls for which one qualifying copy also matches both adjacent lines
in order. Within that group, sort by descending pair count then
opaque ID. Freeze the first occurrence of each predicted work and
row. The rest are repeats. Three lets a first scoring two pass a
repeat scoring five, but never a six. The gap always uses original
scores. The two internal orders and the unconfirmed suffix stay
intact. The ranking has no access to the answer key or the list
of queries whose answers were withdrawn.

Score leaves repeats in place. Tie, One, Two and Three allow gaps
up to zero, one, two and three points. Default moves every confirmed
first ahead of all confirmed repeats. The study changes no production
code. The evaluator uses query IDs to count correct calls leaving
and entering the review list, then counts each correctly located
work and row once. These are separate measures.

## Fixed order

Present and mixed use up to 20 slots per work. Global uses one
top 20 across the panel with answers present. The first fraction
applies to Score through Three. The next applies to Default. The
last six columns count distinct correct rows.

| Panel | Three correct / reviewed | Default correct / reviewed | Score | Tie | One | Two | Three | Default |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | 122/131 | 122/131 | 67 | 69 | 72 | 75 | 79 | 85 |
| Ten works, mixed | 103/122 | 102/122 | 78 | 78 | 78 | 79 | 79 | 80 |
| Ten works, global | 20/20 | 20/20 | 10 | 10 | 14 | 15 | 16 | 20 |
| Later tablets, present | 46/50 | 46/50 | 22 | 22 | 25 | 26 | 29 | 32 |
| Later tablets, mixed | 40/47 | 40/47 | 30 | 30 | 32 | 32 | 32 | 32 |
| Later tablets, global | 20/20 | 20/20 | 10 | 10 | 12 | 15 | 16 | 20 |
| Development, present | 151/154 | 151/154 | 81 | 81 | 91 | 102 | 104 | 109 |
| Development, mixed | 134/150 | 134/150 | 96 | 103 | 104 | 111 | 111 | 113 |
| Development, global | 20/20 | 20/20 | 10 | 12 | 16 | 19 | 19 | 20 |

Against Score, Three replaced 12 correct repeats with 12 correct
calls for other rows in the primary present panel. That kept
**12 of the 18 extra rows (66.7%)** found by Default. In mixed it
replaced one correct repeat with one correct call covering a new row.
In every fixed comparison with Score and Two, each row gained under
Three cost one correct repeat and brought in one correct replacement.
No previously covered correct row disappeared. All gains over Score
were also covered by Default.

## Where did coverage change?

These are the only works where Three gained rows over Score in
any tested order. The first three counts use the fixed present
order. The last two columns give the range of changes in correct
rows for Three against Score across the alternate orders.

| Work | Score | Two | Three | Present gain | Mixed gain |
| --- | ---: | ---: | ---: | ---: | ---: |
| Marduk’s Address to the Demons | 11 | 14 | 17 | +5 to +7 | 0 to +1 |
| Syncretistic Hymn to Gula | 10 | 13 | 14 | +4 | 0 |
| Maqlû I | 11 | 13 | 13 | +1 to +3 | 0 |
| Creation II | 10 | 14 | 17 | +7 to +8 | +2 |
| Creation I | 10 | 17 | 18 | +8 | +2 to +5 |
| Righteous Sufferer I | 10 | 17 | 18 | +8 | +3 to +5 |
| Bullussa-rabi’s Hymn to Gula | 12 | 19 | 19 | +7 to +8 | +3 to +6 |

Eight of the ten primary works had eligible searches. Adapa and
Ox and Horse each had only one retained provenance. The fixed
present gain averaged 1.5 rows per active work over Score and 0.5
over Two. In mixed, the Address went from 17 to 18 at 20/20, Creation II
from 15 to 17, and each of the last three works gained five over
Score. In every work with answers present, the gain over Two was
the same under all tested tie orders. In every mixed work, changing
Two to Three made zero substitutions.

## When can a correct call be lost?

For each of [100 paired tie orders](../row-diversity/plan.md) we
reassigned opaque IDs, marked firsts again and kept masks fixed.
The first two columns give net changes in correct rows. The other
columns count orders with fewer correct calls than Score.

| Panel | Three vs Score | Three vs Two | One declines | Two declines | Three declines | Default declines |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | +10 to +13 | +4 | 0 | 0 | 0 | 25 |
| Ten works, mixed | 0 to +1 | 0 | 0 | 50 | 50 | 96 |
| Ten works, global | +6 | +1 | 0 | 0 | 0 | 0 |
| Later tablets, present | +7 to +8 | +3 | 0 | 0 | 0 | 0 |
| Later tablets, mixed | +2 | 0 | 0 | 0 | 0 | 0 |
| Later tablets, global | +6 to +7 | +1 | 0 | 0 | 0 | 0 |
| Development, present | +23 to +24 | +2 | 0 | 0 | 0 | 0 |
| Development, mixed | +9 to +15 | 0 | 0 | 0 | 0 | 0 |
| Development, global | +7 to +9 | 0 | 0 | 0 | 0 | 0 |

Relative to Score, Three displaced one correct repeat from the
Address in each of the 100 mixed orders on the ten works.
In 50 orders a correct entrant added one distinct
row. In the other 50 an incorrect entrant added none and cost one
correct call. The [two-point analysis](https://github.com/weals-theater/babylon-fragments/blob/af9658b60023654c79bb07b333a30153f96f6577/studies/two-points/result.md)
traced these losses to a wrong confirmation scoring two that
displaced a correct repeat scoring four. There were no additional losses against
Two to classify by score or withdrawal status. No other work had
a net decrease in correct calls under Three. These orders reuse the same queries.
They cannot estimate an error rate for new texts.

## How many rows were attainable?

For the fixed IDs, stability allows only the last selected repeats
to give way to the next unselected firsts. Starting with Score, we
tested each larger exchange until the largest crossed gap exceeded
three. We checked correct counts only after selection, requiring
at least the Score count in each queue. The present Address, Gula
and Maqlû queues admitted seven, five and three possible top sets.
The other seven primary queues admitted one each. In mixed only
the Address allowed a choice, with two sets. All legal fixed sets
met the precision floor in every panel. Three reached the maximum
in each queue. This bound depends on the tie order.

## Evidence and limits

We reused the [BF-24 exclusions](../batch-transfer/result.md),
[BF-23 development sample](../row-diversity/result.md) and
[registered eBL editions and source terms](../../SOURCES.md).
The primary, later and development panels retained 2,300, 738 and
2,607 centers. Respectively 1,325, 502 and 1,884 queries had an
eligible counterpart outside their provenance. Before truncation,
634/728, 229/256 and 905/996 suggestions were correct with answers
available. Mixed masks removed the answer row from both candidates
and context for 653, 260 and 946 queries.

With every answer row withdrawn there were 251, 68 and 327 alerts
and 101, 33 and 117 reviews. With only Gilgameš XI available there
were 74, 41 and 121 alerts with 20 reviews per panel. Every selected
call in these controls was wrong by construction.

The scarce confirmed errors and repeated witnesses limit what we
can infer. Some queries use different reference pools in the same
work. A useful next test would remove the same rows for every query
in each work and compare One and Three on fresh labels. These are
known editorial locations. New attributions require specialist review.

## Reproduction

The study adapts [BF-27](https://github.com/weals-theater/babylon-fragments/blob/af9658b60023654c79bb07b333a30153f96f6577/two_points.py)
to run directly from BF-24 without merging the earlier experiments.
We followed the [plan](plan.md). A separate calculation on the
same inputs used pair intersections, adjacent swaps and enumeration
of reachable selections. It reproduced the six orders' counts,
bounds, exchanges and paired ranges. CPython 3.14.6 passed 209 tests,
README examples and earlier main-branch checks. Use Python 3.9 or
later and curl. Keep downloads outside Git. The program checks
input hashes before scoring.

```sh
set -eu
folder=$(mktemp -d)
base=https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw
curl -fsSL --compressed "$base/Standard_Babylonian_XI.json" -o "$folder/XI.json"
python - "$folder" <<'PY'
import json, pathlib, subprocess, sys
folder = pathlib.Path(sys.argv[1])
for study in ("batch-transfer", "withdrawal-across-works"):
    register = pathlib.Path("studies") / study / "inputs.json"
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
python three_points.py "$folder"
```
