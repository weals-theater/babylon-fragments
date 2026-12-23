# BF-35 · Ten points bring two lines forward without changing the top 20

**23 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../ten_points.py)**

With up to 20 reviews per work, Ten kept **all 85 distinct lines and
122/131 correct matches** found at Nine on the ten primary works.
With some answers hidden, both limits covered **80 lines at 102/122
correct**. Moving from Nine to Ten changed no full list’s membership.
Compared with score order, both limits still lost one correct match
when some answers were hidden.

The difference matters if the reader stops early. In the *Syncretistic
Hymn to Marduk* a new location moved from tenth to ninth place. In the
*Syncretistic Hymn to Gula* one moved from seventeenth to sixteenth.
Each exchanged places with a correct repeat. Both improvements vanished
one suggestion later, when both lists had reached the same lines.

## Five ways to stop early

In [BF-34](../nine-points/result.md), Nine covered one fewer line
than unrestricted search at five of 123 earlier stopping points.
We checked all 123 again. With the original IDs, only these five
cutoffs showed any difference in the number of distinct correct lines
across the three rules. Every match up to these cutoffs was correct.

| Syncretistic hymn | Reviews | Nine lines | Ten lines | Unrestricted lines |
| --- | ---: | ---: | ---: | ---: |
| Marduk | 9 | 8 | 9 | 9 |
| Marduk | 10 | 9 | 9 | 10 |
| Marduk | 11 | 10 | 10 | 11 |
| Gula | 16 | 15 | 16 | 16 |
| Gula | 17 | 16 | 16 | 17 |

For a list of length *n*, we compared each prefix of length 1 to
*n* − 1. Eight of ten primary works produced suggestions. The 131
reviews therefore gave 123 shorter lists. Ten improved coverage over
Nine at two cutoffs, reduced it at none and preserved the number of
correct matches at all of them. These are nested observations. The
two gains do not add any new lines to the complete lists.

Both predictions held. **The order still differs from unrestricted
search.** Ten selected a different query at five ranks, 10–12 in the
hymn to Marduk and 17–18 in the hymn to Gula. At three cutoffs the
unrestricted rule still showed one more correct line. It made no
difference to the number of correct matches. No mixed, pooled,
later-tablet or development list changed order against Nine or Default.

## Full review lists

Score puts matches confirmed on both adjacent lines first, then sorts
each group by central pair score and opaque ID. Within the confirmed
group, the first prediction of a work and row marks a new location.
Subsequent predictions of it are repeats. Ten lets a first pass a repeat
up to ten original points stronger. A three can pass a thirteen but
must stay behind a fourteen. Both internal orders and the unconfirmed
suffix stay fixed. Default moves all confirmed firsts ahead of repeats.
The winners are fixed before ranking. Only evaluation uses labels.

Count each correct query–work match once and each distinct correct
work–row location once. Present and mixed use up to 20 reviews per
work. Mixed withholds the answer for a fixed subset of queries. Global
uses one pooled top 20 per panel with answers present. The last column
counts correct suggestions leaving and entering the selection when
moving from Score to Ten.

| Panel | Score correct | Ten correct | Score lines | Nine lines | Ten lines | Correct out / in vs Score |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | 122/131 | 122/131 | 67 | 85 | 85 | 18 / 18 |
| Ten works, mixed | 103/122 | 102/122 | 78 | 80 | 80 | 3 / 2 |
| Ten works, global | 20/20 | 20/20 | 10 | 20 | 20 | 10 / 10 |
| Later tablets, present | 46/50 | 46/50 | 22 | 32 | 32 | 10 / 10 |
| Later tablets, mixed | 40/47 | 40/47 | 30 | 32 | 32 | 2 / 2 |
| Later tablets, global | 20/20 | 20/20 | 10 | 20 | 20 | 10 / 10 |
| Development, present | 151/154 | 151/154 | 81 | 109 | 109 | 28 / 28 |
| Development, mixed | 134/150 | 134/150 | 96 | 113 | 113 | 17 / 17 |
| Development, global | 20/20 | 20/20 | 10 | 20 | 20 | 10 / 10 |

Nine had already selected the maximum number of confirmed firsts
at each full cutoff. Widening the gap can only move firsts forward.
Their stable internal order fixes the selected IDs once that maximum
is reached. We verified membership against Nine and Default in all
72 fixed and 4,700 alternate lists, including 10 and 600 empty lists
respectively. Ten retained all 18 extra lines over Score in the fixed
primary present lists. No correct line was lost.

## Errors and uncertainty

The mixed panel lost one correct match against Score. Three correct
repeats left, two correct firsts and one wrong first entered. This
error in *Marduk’s Address to the Demons* [already occurred at six
points](../six-points/result.md#which-errors-did-the-sixth-point-introduce)
with the incoming answer available. In the *Dialogue of Pessimism*
with answers present, Nine and Ten both gave three correct matches in
the first four and four in the first five. Score had four and five
respectively. That early loss disappeared by the full cutoff.

We marked firsts anew for [100 paired tie orders](../row-diversity/plan.md)
with masks fixed. Ten improved coverage over Nine at two shorter
cutoffs in each order and trailed Default at three. Full-list losses
against Score were the same for Nine and Ten in each trial. They all
came from the Address.

| Correct matches lost vs Score | Orders with all answers | Orders with some hidden |
| ---: | ---: | ---: |
| 0 | 75 | 4 |
| 1 | 25 | 44 |
| 2 | 0 | 47 |
| 3 | 0 | 5 |

Among legal selections that preserved at least the Score correct
count in every fixed list, the maxima were 85 lines present, 80 mixed
and 20 global on the primary panel. Ten reached 80 mixed lines by
choosing the only one of four legal selections in the Address that lost
a match. [Five](../five-points/result.md) kept 103/122 correct at the
same coverage in the original order.

## Data and controls

We reused the [BF-24 exclusions](../batch-transfer/plan.md),
[development sample](../row-diversity/plan.md) and [source credits](../../SOURCES.md).
We held out entire provenance groups and excluded uncertain placements,
modern restorations and catalogue clues. An eligible center required a
counterpart at the same row outside its group. Adapa and Ox and Horse
had none. Withholding a row removed every reading of it from candidates
and adjacent context. We preserved gaps and line boundaries.

| Panel | Centers | Eligible queries | Masked in mixed | Correct before cutoff, present | Row withdrawn, alerts / reviews | XI only, alerts / reviews |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works | 2,300 | 1,325 | 653 | 634/728 | 251 / 101 | 74 / 20 |
| Later tablets | 738 | 502 | 260 | 229/256 | 68 / 33 | 41 / 20 |
| Development | 2,607 | 1,884 | 946 | 905/996 | 327 / 117 | 121 / 20 |

With all answers withdrawn or only Gilgameš XI available, every
review was wrong by construction. The trials reuse known editorial
alignments. Two earlier appearances in two hymns cannot establish a
benefit on new works. A useful next test would give each work one
shared incomplete reference and check the results against fresh labels.

## Reproduction

We followed the [plan](plan.md) from 27bee77 and reproduced BF-34
before scoring. The [shared evaluator](../../six_points.py) and
production search are unchanged. Independent enumeration using
direct pair intersections, adjacent swaps and counts at every cutoff
agreed on all thirteen rules, membership, positions, bounds and losses.
CPython 3.14.6 passed 287 tests and six README examples. Use Python
3.9 or later and curl. Keep the hash-checked inputs outside Git.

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
python nine_points.py "$folder"
python ten_points.py "$folder"
```

Use the same folder to check the fixed examples. The last two columns
give distinct correct lines and correct matches.

```sh
python - "$folder" <<'PY'
import sys
from pathlib import Path
from batch_transfer import load
from ten_points import BF35
from six_points import locations, orders, searches
panels, control, _ = load(Path(sys.argv[1]))
groups = searches(panels, control)
for work, budgets in (("erish", (9, 10, 11)), ("gula2", (15, 16, 17, 20)),
                      ("dialogue", (4, 5, 20))):
    batch = groups[work]["present"]
    ranked = orders(batch.hits, study=BF35)
    for budget in budgets:
        for rule in ("score", "nine", "ten", "default"):
            found = locations(ranked[rule][:budget], batch.correct)
            print(work, budget, rule, len(set(found)), len(found))
PY
```
