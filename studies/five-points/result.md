# BF-30 · Five points keep two more rows with the same mixed losses

**23 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../five_points.py)**

On ten works with answers available, allowing a five-point gap covered
**83 distinct correct rows at 122/131 correct (93.1%)** with up to
20 reviews per work. It kept all 81 rows from the four-point rule.
Two correct repeats left and two correct calls for new rows entered.
That gain of two rows with **zero net loss of correct calls** held
in all 100 alternative tie orders.

With some answers withdrawn, both rules covered **80 rows at 103/122
correct (84.4%)** in the fixed order. They picked the same calls in
each work, both here and in every alternative order. The prediction
of extra coverage with answers present held. The predicted additional
mixed loss failed to appear. Both rules still lost correct calls
against score order in **83 of 100** alternative mixed orders.

## Fixed results

[Batch search](../../README.md#review-a-batch-of-line-searches) puts
calls confirmed on both adjacent lines by one qualifying copy first.
Score orders each group by descending central pair count and then
ascending opaque ID. Within the confirmed group, mark the first call
for each predicted work and row. The others are repeats. Five lets
a first scoring two pass a repeat scoring seven, never an eight.
The limit uses original scores even after several moves. Both internal
orders and the entire unconfirmed suffix remain stable.

Tie permits only equal scores. One through Five allow successively
larger gaps. Default puts all confirmed firsts ahead of all confirmed
repeats. We left production search unchanged. Only the evaluator sees
the answers. We use query IDs to identify correct calls leaving and
entering each list and count distinct correct work and row pairs.

Present and mixed take up to 20 per work. Global takes one top 20
with answers available. The first fraction holds for Score through
Five. The second holds for Default. The other columns count distinct
correct rows.

| Panel | Five correct / reviewed | Default correct / reviewed | Score | Tie | One | Two | Three | Four | Five | Default |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | 122/131 | 122/131 | 67 | 69 | 72 | 75 | 79 | 81 | 83 | 85 |
| Ten works, mixed | 103/122 | 102/122 | 78 | 78 | 78 | 79 | 79 | 80 | 80 | 80 |
| Ten works, global | 20/20 | 20/20 | 10 | 10 | 14 | 15 | 16 | 18 | 18 | 20 |
| Later tablets, present | 46/50 | 46/50 | 22 | 22 | 25 | 26 | 29 | 30 | 31 | 32 |
| Later tablets, mixed | 40/47 | 40/47 | 30 | 30 | 32 | 32 | 32 | 32 | 32 | 32 |
| Later tablets, global | 20/20 | 20/20 | 10 | 10 | 12 | 15 | 16 | 17 | 17 | 20 |
| Development, present | 151/154 | 151/154 | 81 | 81 | 91 | 102 | 104 | 107 | 109 | 109 |
| Development, mixed | 134/150 | 134/150 | 96 | 103 | 104 | 111 | 111 | 113 | 113 | 113 |
| Development, global | 20/20 | 20/20 | 10 | 12 | 16 | 19 | 19 | 20 | 20 | 20 |

Five kept all 67 rows from Score on the primary present panel.
It exchanged 16 correct repeats for 16 correct calls to new locations,
retaining **16 of the 18 extra rows (88.9%)** from Default. In mixed
it exchanged two correct repeats for two correct entrants. In every
fixed list, each exchange under Five against Score or Four gained
one row and preserved the correct count. No original correct row was
lost. Every gain over Score was also covered by Default.

## Where correct calls were lost

We repeated the comparisons with [100 paired ID orders](../row-diversity/plan.md),
marking firsts again each time and holding masks fixed. The table
shows losses against the matching Score list in the primary mixed
panel. The final column counts additional distinct correct rows.

| Correct calls lost at Four | Correct calls lost at Five | Orders | Rows gained at Five |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 17 | 2 |
| 1 | 1 | 60 | 1 |
| 2 | 2 | 23 | 0 |

All losses came from Marduk’s Address to the Demons. In each order
two correct repeats left the Score top 20. In 17 orders both
replacements were correct. In 60 only one was correct. In 23 both
were wrong. Across the 100 lists this totals 200 correct exits,
94 correct entrants and 106 fewer correct review slots. The same
queries recur in these lists. The counts measure sensitivity to tie
order and cannot estimate the probability of error in new works.

All 83 declines already occurred under Four. None appeared, deepened
or recovered at Five. There were zero membership changes against Four
in any mixed or global list across the three panels. This leaves no
new wrong entrants to classify by score or answer availability.
[BF-29](https://github.com/weals-theater/babylon-fragments/blob/354d64c3a12d8b642fd5343e44c55cb2818040d7/studies/four-points/result.md)
documents how a wrong two-point confirmation can replace a correct
repeat scoring six, even when the answer is available.

## Which works gained?

The following works account for every gain over Score in per-work
lists. The three counts use fixed IDs with answers present. The last
two columns show changes for Five against Score across alternate orders.

| Work | Score | Four | Five | Present gain | Mixed gain |
| --- | ---: | ---: | ---: | ---: | ---: |
| Marduk’s Address to the Demons | 11 | 18 | 19 | +7 to +9 | 0 to +2 |
| Syncretistic Hymn to Gula | 10 | 15 | 16 | +6 | 0 |
| Maqlû I | 11 | 13 | 13 | +1 to +3 | 0 |
| Creation II | 10 | 18 | 19 | +9 to +10 | +2 |
| Creation I | 10 | 19 | 20 | +10 | +3 to +6 |
| Righteous Sufferer I | 10 | 19 | 20 | +10 | +4 to +6 |
| Bullussa-rabi’s Hymn to Gula | 12 | 20 | 20 | +8 to +9 | +3 to +6 |

Eight primary works had eligible calls. Adapa and Ox and Horse had
only one retained provenance each. Among the eight active works
Five averaged two more rows than Score and 0.25 more than Four in
the fixed present lists. Each work's gain over Four stayed constant
under alternate orders. In the mixed lists with the original IDs,
the Address rose from 17 to 19 rows over Score, Creation II from 15 to 17, Creation I
and Righteous Sufferer I each from 14 to 20, and Bullussa-rabi’s
Hymn to Gula from 15 to 20. All other work-level changes were zero.

## Paired sensitivity

The first two columns show changes in correct rows for Five.
The last three count orders with fewer correct calls than Score.
Only the primary mixed lists lost correct calls at Five.

| Panel | Five vs Score | Five vs Four | Four declines | Five declines | Default declines |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | +14 to +17 | +2 | 0 | 0 | 25 |
| Ten works, mixed | 0 to +2 | 0 | 83 | 83 | 96 |
| Ten works, global | +8 | 0 | 0 | 0 | 0 |
| Later tablets, present | +9 to +10 | +1 | 0 | 0 | 0 |
| Later tablets, mixed | +2 | 0 | 0 | 0 | 0 |
| Later tablets, global | +7 to +8 | 0 | 0 | 0 | 0 |
| Development, present | +28 to +29 | +2 | 0 | 0 | 0 |
| Development, mixed | +11 to +17 | 0 | 0 | 0 | 0 |
| Development, global | +8 to +10 | 0 | 0 | 0 | 0 |

## Bounds, controls and limits

At a fixed cutoff a stable selection can only replace the last
selected repeats with the next unselected firsts. Starting at Score
we checked successively larger exchanges until the largest crossed
gap exceeded five. We then used the labels to find the maximum row
coverage that retained at least the original correct count per queue.
With fixed IDs the Address, Gula and Maqlû admitted nine, seven and
three top sets respectively with answers present. The remaining seven
primary works admitted one each. In the primary mixed panel only the
Address allowed alternatives, with three sets. All legal fixed sets met the precision
floor. Five attained the maximum in every queue. Changing the order
of equal scores can change which sets are possible.

We reused the [BF-24 screens](../batch-transfer/result.md),
[BF-23 sample](../row-diversity/result.md) and [source credits](../../SOURCES.md).
The primary, later and development panels retained 2,300, 738 and
2,607 centers. Respectively 1,325, 502 and 1,884 queries had eligible
counterparts outside their provenance. With answers present, 634/728,
229/256 and 905/996 suggestions were correct before truncation.
Mixed masks removed the answer from reference centers and context
for 653, 260 and 946 queries.

With every answer row withdrawn, 251, 68 and 327 alerts yielded
101, 33 and 117 reviews. Searching only Gilgameš XI yielded 74, 41
and 121 alerts with 20 reviews per panel. All reviewed calls in
both controls were wrong by construction.

The two extra primary rows came from just two works. Mixed masks
allow different queries to see different reference pools. A useful
next check would freeze one incomplete reference per work and compare
the limits on new labels. The study measures known editorial locations
in related witnesses. Any new identification needs specialist review.

## Reproduction

We followed the [plan](plan.md). The script adapts
[BF-29](https://github.com/weals-theater/babylon-fragments/blob/354d64c3a12d8b642fd5343e44c55cb2818040d7/four_points.py)
to run directly on main at 38e71a2 without the pending studies.
A separate calculation on the same displays used pair intersections,
adjacent swaps and enumeration of stable selections. It reproduced
all eight orders' counts, bounds, exchanges and joint loss counts.
CPython 3.14.6 passed 211 tests and the README examples. Use Python
3.9 or later and curl. Keep inputs outside Git. The script checks
the pinned hashes.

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
python five_points.py "$folder"
```
