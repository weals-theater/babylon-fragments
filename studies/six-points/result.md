# BF-31 · A sixth point gains one row but can cost a correct call

**23 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../six_points.py)**

With answers available, Six covered **84 distinct correct rows at
122/131 correct (93.1%)** across ten works. It kept all 83 rows
from Five. A correct repeat left the top 20 in Marduk’s Address
to the Demons and a correct call for a new row took its place.

When some answers were withdrawn, the same change in policy kept
**80 rows but lost one correct call**. Precision fell from 103/122
(84.4%) to 102/122 (83.6%). The correct answer to the incoming
query was still available. Both predictions held. Even with all
answers present, Six lost a correct call against Five under 25 of
100 alternate tie orders. We would keep Five over Six on this evidence.

## What changes at six points?

[Batch search](../../README.md#review-a-batch-of-line-searches) puts
calls confirmed on both adjacent lines by one qualifying copy first.
Score sorts each group by descending central pair count then opaque
query ID. Within the confirmed group, mark the first occurrence of
each predicted work and row. Later calls for it are repeats.

Tie allows a first to pass repeats with equal scores. One through
Six increase the allowed gap in original scores. Six lets a first
scoring two pass a repeat scoring eight, never a nine, even through
several moves. Firsts and repeats keep their respective internal
orders. The unconfirmed suffix stays fixed. Default gives all
confirmed firsts priority over all confirmed repeats. All methods
share the same winners. We left production search unchanged.

Only the evaluator uses labels. Count correct calls by query ID and
distinct correct locations by work and row. Count a substitution
when a different ID enters the selected set. Reordering the same
IDs within the list counts as zero substitutions.

## Fixed order

Present and mixed take up to 20 reviews per work. Global takes one
pooled top 20 with answers present. The two fractions give correct
calls per review. Score through Five share the Five fraction. Six
and Default share the Six fraction. The last five columns count
distinct correct rows.

| Panel | Five correct | Six correct | Score | Three | Five | Six | Default |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | 122/131 | 122/131 | 67 | 79 | 83 | 84 | 85 |
| Ten works, mixed | 103/122 | 102/122 | 78 | 79 | 80 | 80 | 80 |
| Ten works, global | 20/20 | 20/20 | 10 | 16 | 18 | 18 | 20 |
| Later tablets, present | 46/50 | 46/50 | 22 | 29 | 31 | 31 | 32 |
| Later tablets, mixed | 40/47 | 40/47 | 30 | 32 | 32 | 32 | 32 |
| Later tablets, global | 20/20 | 20/20 | 10 | 16 | 17 | 19 | 20 |
| Development, present | 151/154 | 151/154 | 81 | 104 | 109 | 109 | 109 |
| Development, mixed | 134/150 | 134/150 | 96 | 111 | 113 | 113 | 113 |
| Development, global | 20/20 | 20/20 | 10 | 19 | 20 | 20 | 20 |

In the primary present lists, Six replaced 17 correct repeats with
17 correct calls for new rows against Score. It kept all original
rows and **17 of the 18 gains (94.4%)** from Default. In mixed, three
correct repeats left the Score lists, two correct entrants added
rows and one wrong entrant reduced the correct count. In every fixed
comparison Six kept every correct row covered by Score and Five.
All gains over Score also appeared under Default.

In the Address, Five and Six respectively covered 19 and 20 rows
with 20/20 correct when answers were available. In mixed both covered
19 rows, but Six fell from 20 to 19 correct calls. Every other work
kept the same selected IDs as Five in both fixed per-work comparisons.
The pooled later-tablet list gained two correct rows over Five by
replacing two correct repeats. The other pooled lists were unchanged
in membership.

## Which errors did the sixth point introduce?

For each of [100 paired tie orders](../row-diversity/plan.md), assign
the same alternative IDs to all methods, mark firsts again and keep
the masks fixed. Losses are relative to the Score result for that
same order. The last two columns count orders in the ten-work panel.

| Lost at Five | Lost at Six | Present orders | Mixed orders |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 75 | 4 |
| 0 | 1 | 25 | 13 |
| 1 | 1 | 0 | 31 |
| 1 | 2 | 0 | 29 |
| 2 | 2 | 0 | 18 |
| 2 | 3 | 0 | 5 |

Against Five, Six replaced exactly one correct repeat in every order.
With answers present it added one correct row in 75 orders. In the
other 25 it gained no row and lost one correct call. The mixed
comparison gained one row in 53 orders and lost one correct call
with no row gain in **47 orders**.

In mixed, 83 orders already lost correct calls at Five against Score.
Of these, 34 worsened and 49 stayed at the same loss. Another 13
orders lost a call for the first time. None recovered. Six therefore
lost at least one correct call in **96 orders**, including 44 with
one loss, 47 with two and five with three.

All additional declines came from the Address. A wrong confirmed
call scoring two displaced a correct repeat scoring eight. This
happened with the incoming answer available in all 25 present losses
and in 23 of the 47 mixed losses. It was missing in the other 24.
These counts describe different orderings of the same queries.
They cannot estimate the error probability on a new text.

## Coverage by work

These are the only works that gained correct rows over Score in
any per-work comparison under Six. The first three counts use the
fixed present order. The last two columns show gains over Score in
the alternate orders.

| Work | Score | Five | Six | Present gain | Mixed gain |
| --- | ---: | ---: | ---: | ---: | ---: |
| Marduk’s Address to the Demons | 11 | 19 | 20 | +7 to +10 | 0 to +3 |
| Syncretistic Hymn to Gula | 10 | 16 | 16 | +6 | 0 |
| Maqlû I | 11 | 13 | 13 | +1 to +3 | 0 |
| Creation II | 10 | 19 | 19 | +9 to +10 | +2 |
| Creation I | 10 | 20 | 20 | +10 | +3 to +6 |
| Righteous Sufferer I | 10 | 20 | 20 | +10 | +4 to +6 |
| Bullussa-rabi’s Hymn to Gula | 12 | 20 | 20 | +8 to +9 | +3 to +6 |

Eight primary works had eligible calls. Adapa and Ox and Horse
each had only one retained provenance. The fixed present gain
averaged 2.125 rows over Score and 0.125 over Five per active work.
With the original mixed IDs the Address went from 17 to 19 rows
over Score and Creation II went from 15 to 17. Creation I and
Righteous Sufferer I each went from 14 to 20, and Bullussa-rabi’s
Hymn to Gula from 15 to 20. Only the Address lost precision.

## Does Six select the same calls as Default?

The first two columns show changes in correct rows under alternate
orders. Declines count orders with fewer correct calls at Six than
at Five. The last column counts substitutions between Six and Default.
It was constant across the original and all 100 alternate orders.

| Panel | Six vs Score | Six vs Five | Declines vs Five | Substitutions vs Default |
| --- | ---: | ---: | ---: | ---: |
| Ten works, present | +14 to +18 | 0 to +1 | 25 | 1 |
| Ten works, mixed | 0 to +3 | 0 to +1 | 47 | 0 |
| Ten works, global | +8 | 0 | 0 | 2 |
| Later tablets, present | +9 to +10 | 0 | 0 | 1 |
| Later tablets, mixed | +2 | 0 | 0 | 0 |
| Later tablets, global | +9 to +10 | +2 | 0 | 1 |
| Development, present | +28 to +29 | 0 | 0 | 0 |
| Development, mixed | +11 to +17 | 0 | 0 | 0 |
| Development, global | +8 to +10 | 0 | 0 | 0 |

Six and Default selected exactly the same IDs in every mixed list.
The one present substitution in the primary panel came from the
Syncretistic Hymn to Gula. The later-tablet substitution came from
Creation II. No per-work list outside the Address lost correct calls
against Score or Five at Six.

## Attainable coverage and controls

For fixed IDs, keeping both internal orders allows only the last
selected repeats to yield to the next unselected firsts. Starting
at Score, we checked each larger exchange until the largest original
gap crossed exceeded six. We then counted rows for selections that
preserved at least the original number of correct calls in each queue.

The primary present queues for the Address, Gula and Maqlû allowed
ten, seven and three selections. Each other work allowed one. In the
primary mixed panel only the Address allowed alternatives. Of four
possible selections there, one lost precision. Six chose that set.
Five reached the same 80 rows across the panel without that loss.
The maximum attainable at the Score precision floor was 84 rows
present, 80 mixed and 18 in the global list. The other panels had
no unsafe fixed selections. The bounds depend on the tie order.

We reused the [BF-24 screens](../batch-transfer/result.md),
[BF-23 sample](../row-diversity/result.md) and [source credits](../../SOURCES.md).
The primary, later and development panels retained 2,300, 738 and
2,607 centers. Respectively 1,325, 502 and 1,884 queries had eligible
counterparts outside their provenance. With answers present, 634/728,
229/256 and 905/996 suggestions were correct before truncation.
Mixed masks removed answer rows from reference centers and context
for 653, 260 and 946 queries.

With every answer row withdrawn, 251, 68 and 327 alerts led to 101,
33 and 117 reviews. With only Gilgameš XI available, 74, 41 and 121
alerts led to 20 reviews per panel. Every selected call was wrong
by construction in these two controls.

One work explains the entire primary difference. A useful next test
would compare Five and Six with one shared incomplete reference per
work and fresh labels. We measured recovery of known locations in
public editorial alignments. A new attribution needs specialist review.

## Reproduction

We followed the [plan](plan.md) and adapted
[BF-30](https://github.com/weals-theater/babylon-fragments/blob/dced1fcdbd1f0c5954645a6ea1c7605fd97d515b/five_points.py)
to run on main at 38e71a2 without merging earlier studies. A separate
calculation on the same inputs used pair intersections, adjacent
swaps and enumeration of reachable selections. It reproduced all
nine rankings' counts, bounds, substitutions, joint losses and error
sources. CPython 3.14.6 passed 212 tests and the README examples.
Use Python 3.9 or later and curl. Keep downloads outside Git. The
script checks each input hash before scoring.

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
python six_points.py "$folder"
```
