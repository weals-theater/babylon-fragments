# BF-29 · Two more correct rows at four points, with new losses when answers are missing

**23 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../four_points.py)**

With answers available and up to 20 reviews per work, Four covered
**81 distinct correct rows at 122/131 correct (93.1%)** on the ten
primary works. It kept all 79 rows from Three. Two correct repeats
left and two correct calls for new rows entered. The gain of two
rows with zero net loss held across all 100 alternative tie orders.

With some answers withdrawn, the fixed order gained one row over
Three at **80 rows and 103/122 correct (84.4%)**. That gain was
fragile. In 44 alternative orders Four gained one row at unchanged
precision. In the other **56 orders Four gained no rows and lost one
correct call against Three**. Both predictions held. The extra point
is risky when the reference is incomplete.

## How a repeat moves

[Batch search](../../README.md#review-a-batch-of-line-searches) puts
calls confirmed on both sides by the same qualifying copy first.
Within this group we mark each first predicted work and row in
descending central pair score, then ascending opaque ID order. A
repeat is any later call for that location. Four lets a first
scoring two pass a repeat scoring six, never a seven. All comparisons
use original points. Firsts and repeats each keep their internal
order. The unconfirmed suffix stays fixed. Only the evaluator sees
the answers.

Score leaves repeats in place. Tie allows equal scores only. One
through Four set successively larger maximum gaps. Default lets
every first pass every repeat in the confirmed group. No production
code changed. We compare the sets of correct query IDs for each
review list. Net loss equals correct exits minus correct entrants.
We count each correctly identified work and row once for coverage.

## Fixed order

Present and mixed take up to 20 per work. Global takes one top 20
with answers available. The first fraction holds for Score through
Four. The second holds for Default. Remaining columns count distinct
correct rows.

| Panel | Four correct / reviewed | Default correct / reviewed | Score | Tie | One | Two | Three | Four | Default |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | 122/131 | 122/131 | 67 | 69 | 72 | 75 | 79 | 81 | 85 |
| Ten works, mixed | 103/122 | 102/122 | 78 | 78 | 78 | 79 | 79 | 80 | 80 |
| Ten works, global | 20/20 | 20/20 | 10 | 10 | 14 | 15 | 16 | 18 | 20 |
| Later tablets, present | 46/50 | 46/50 | 22 | 22 | 25 | 26 | 29 | 30 | 32 |
| Later tablets, mixed | 40/47 | 40/47 | 30 | 30 | 32 | 32 | 32 | 32 | 32 |
| Later tablets, global | 20/20 | 20/20 | 10 | 10 | 12 | 15 | 16 | 17 | 20 |
| Development, present | 151/154 | 151/154 | 81 | 81 | 91 | 102 | 104 | 107 | 109 |
| Development, mixed | 134/150 | 134/150 | 96 | 103 | 104 | 111 | 111 | 113 | 113 |
| Development, global | 20/20 | 20/20 | 10 | 12 | 16 | 19 | 19 | 20 | 20 |

Against Score, Four displaced 14 correct repeats in the primary
present panel and replaced all 14 with correct calls for new rows.
This kept **14 of the 18 extra rows (77.8%)** found by Default.
In mixed it replaced two correct repeats with two correct entrants.
For every fixed list, all exchanges against Score and Three gained
one row each with zero net loss of correct calls. No previously
covered row disappeared. All gains over Score were also Default gains.

## How the mixed result changes with equal scores

For each of [100 alternate ID orders](../row-diversity/plan.md)
we kept masks fixed, recomputed firsts and compared all methods
using the same tie keys. Losses below are relative to Score, with
up to 20 calls per work on the ten primary works.

| Correct calls lost under Three | Correct calls lost under Four | Orders | Extra correct rows under Four vs Score |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 17 | 2 |
| 0 | 1 | 33 | 1 |
| 1 | 1 | 27 | 1 |
| 1 | 2 | 23 | 0 |

Four lost at least one correct call in **83 orders**. There were
33 newly affected orders and 50 that already lost a call under
Three. In 23 of those 50, Four lost a second call. This explains
why the fourth point worsened 56 orders even though the number
with any loss increased by 33.

Every additional loss came from Marduk’s Address to the Demons.
Each time, one wrong confirmed call scoring two displaced a
correct repeat scoring six. The incoming answer was unavailable
in 36 orders and available in 20. Even a present answer can lose
to a competing location. The other works had no precision declines
under Four. These are different orders of the same queries.
The counts cannot estimate an error probability on unseen works.

## Which works gained rows?

Only the following works gained rows over Score in any tested
per-work order. The first three counts use the fixed present order.
The last two columns show paired changes in rows for Four versus
Score under alternate orders.

| Work | Score | Three | Four | Present gain | Mixed gain |
| --- | ---: | ---: | ---: | ---: | ---: |
| Marduk’s Address to the Demons | 11 | 17 | 18 | +6 to +8 | 0 to +2 |
| Syncretistic Hymn to Gula | 10 | 14 | 15 | +5 | 0 |
| Maqlû I | 11 | 13 | 13 | +1 to +3 | 0 |
| Creation II | 10 | 17 | 18 | +8 to +9 | +2 |
| Creation I | 10 | 18 | 19 | +9 | +3 to +6 |
| Righteous Sufferer I | 10 | 18 | 19 | +9 | +4 to +6 |
| Bullussa-rabi’s Hymn to Gula | 12 | 19 | 20 | +8 to +9 | +3 to +6 |

Eight primary works had calls. Adapa and Ox and Horse had one
retained provenance each. The fixed present gain averaged 1.75
rows over Score and 0.25 over Three per active work. Each work's
present gain over Three held across all 100 orders. In fixed mixed
lists the Address rose from 17 to 19 against Score and Creation II
from 15 to 17. Creation I and Righteous Sufferer I each rose from
14 to 20 and Bullussa-rabi’s Hymn to Gula from 15 to 20. Relative
to Three those gains were one, zero, one, one and zero respectively.
Only the Address varied against Three under alternate orders.

## Paired changes across panels

The first two columns show changes in distinct correct rows. The
remaining columns count orders with fewer correct calls than Score.
One and Tie had no declines in any panel.

| Panel | Four vs Score | Four vs Three | Three declines | Four declines | Default declines |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | +12 to +15 | +2 | 0 | 0 | 25 |
| Ten works, mixed | 0 to +2 | 0 to +1 | 50 | 83 | 96 |
| Ten works, global | +8 | +2 | 0 | 0 | 0 |
| Later tablets, present | +8 to +9 | +1 | 0 | 0 | 0 |
| Later tablets, mixed | +2 | 0 | 0 | 0 | 0 |
| Later tablets, global | +7 to +8 | +1 | 0 | 0 | 0 |
| Development, present | +26 to +27 | +3 | 0 | 0 | 0 |
| Development, mixed | +11 to +17 | +2 | 0 | 0 | 0 |
| Development, global | +8 to +10 | +1 | 0 | 0 | 0 |

## Attainable coverage and controls

Keeping both internal orders fixed permits only the last selected
repeats to give way to the next unselected firsts. Starting at Score,
we evaluated each larger exchange until the largest crossed gap
exceeded four. Only then did we check the answer key. On the primary
present panel the Address, Gula and Maqlû admitted eight, six and
three possible selections. All other works admitted one each. In
mixed only the Address admitted alternatives, with three selections.
With fixed IDs every legal selection kept at least the original
correct count in its queue. Four reached the maximum coverage in
every queue. The mixed counterexample shows why this bound depends
on how ties are settled.

We reused the [BF-24 screens](../batch-transfer/result.md),
[BF-23 sample](../row-diversity/result.md) and [source credits](../../SOURCES.md).
The primary, later and development panels retained 2,300, 738 and
2,607 centers. Respectively 1,325, 502 and 1,884 queries had eligible
counterparts outside their provenance. With answers present, 634/728,
229/256 and 905/996 suggestions were correct before truncation.
The mixed masks removed answer rows from both centers and context
for 653, 260 and 946 queries.

With all answer rows withdrawn, 251, 68 and 327 alerts led to
101, 33 and 117 reviews. With only Gilgameš XI available, 74, 41
and 121 alerts led to 20 reviews per panel. Every reviewed call
in both controls was wrong by construction.

Queries can see different reference pools in mixed lists. A useful
next check would withhold the same rows for every query in a work
and compare Three and Four on fresh labels. These public alignments
and related witnesses measure recovery of known locations. A new
identification would require specialist review.

## Reproduction

The script adapts [BF-28](https://github.com/weals-theater/babylon-fragments/blob/fc39426ecb274668f4e71b301c61cacfe8d00ab8/three_points.py)
to run directly on the BF-24 main branch. We followed the [plan](plan.md).
An independent calculation on the same displays used direct pair
intersections, adjacent swaps and enumeration of stable selections.
It reproduced all seven orders' counts, bounds, replacements,
joint losses and tie ranges. CPython 3.14.6 passed 211 tests,
the README examples and prior main-branch checks. Use Python 3.9
or later and curl. Keep inputs outside Git. The script checks
the pinned hashes before scoring.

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
python four_points.py "$folder"
```
