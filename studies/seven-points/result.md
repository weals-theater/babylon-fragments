# BF-32 · Seven points recover all 18 extra lines in the ten-work test

**23 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../seven_points.py)**

With answers available and up to 20 reviews per work, Seven kept all
84 lines found at Six and added one in the *Syncretistic Hymn to Gula*.
That brought coverage to **85 distinct correct lines at 122/131 correct
matches (93.1%)**. One correct repeat left the list and one correct
match for a new line entered. The same gain held in all 100 alternative
tie orders.

With some answers hidden, moving from Six to Seven changed no selections.
Both covered **80 lines at 102/122 correct (83.6%)**. Score order gave
78 lines at 103/122 (84.4%). The one lost match in *Marduk’s Address to
the Demons* had already dropped out of the list at Six. Both predictions held. The
seven-point limit still admits errors that score order avoids.

## What counted as a gain?

We kept the [batch search](../../README.md#review-a-batch-of-line-searches)
winners. Score puts suggestions confirmed on both sides first, then sorts
each group by central pair score and opaque query ID. Within the confirmed
group, the first suggestion for a work and row marks a new location.
Later suggestions for it are repeats. Seven lets a first pass repeats
up to seven original points stronger. A two can pass a nine and must
stay behind a ten, even after other moves. The two internal orders and
the unconfirmed suffix stay fixed. Default prioritizes all confirmed
firsts without a score limit.

We counted a correct match once per selected query and work. Several
correct matches can locate the same editorial line. We counted that
line once per work. Ranking used no answer labels. For each comparison
we checked which IDs left and entered the review list, then counted
correct calls and distinct correct locations on both sides.

## Fixed order

Present and mixed use separate budgets of 20 per work. Mixed removes
the correct row for a fixed subset of queries. Global uses a single
top 20 across the panel with answers present. Six and Seven had the
same number of correct matches in every row. The last column counts
correct calls leaving and entering when moving from Six to Seven.

| Panel | Score correct | Seven correct | Score lines | Six lines | Seven lines | Correct out / in |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | 122/131 | 122/131 | 67 | 84 | 85 | 1 / 1 |
| Ten works, mixed | 103/122 | 102/122 | 78 | 80 | 80 | 0 / 0 |
| Ten works, global | 20/20 | 20/20 | 10 | 18 | 20 | 2 / 2 |
| Later tablets, present | 46/50 | 46/50 | 22 | 31 | 32 | 1 / 1 |
| Later tablets, mixed | 40/47 | 40/47 | 30 | 32 | 32 | 0 / 0 |
| Later tablets, global | 20/20 | 20/20 | 10 | 19 | 20 | 1 / 1 |
| Development, present | 151/154 | 151/154 | 81 | 109 | 109 | 0 / 0 |
| Development, mixed | 134/150 | 134/150 | 96 | 113 | 113 | 0 / 0 |
| Development, global | 20/20 | 20/20 | 10 | 20 | 20 | 0 / 0 |

Only two individual works changed membership from Six to Seven.
In the primary panel the *Syncretistic Hymn to Gula* went from 16 to
17 lines. In the later tablets *Creation II* went from 19 to 20.
Each gained a correct first scoring two in place of a correct repeat
scoring nine, keeping 20/20 correct. Neither lost a line. Eight primary
works had eligible suggestions. Adapa and Ox and Horse each had only
one retained provenance. The gain over Six averaged 0.125 lines per
active primary work, all from one hymn.

Against Score, Seven replaced 18 correct repeats with 18 correct
matches for new lines in the primary present lists. In mixed it
displaced three correct repeats. Two correct entrants added two lines.
A wrong entrant cost one match even though its answer was available.
The [six-point analysis](../six-points/result.md#which-errors-did-the-sixth-point-introduce)
traces that error. No per-work list outside the Address lost a correct
match against Score in either condition.

## What varies with ties?

We applied each of the [100 alternative ID orders](../row-diversity/plan.md)
to every rule, kept the masks fixed and marked firsts again. We compared
each rule with Score in the same order. The table counts orders on the
ten primary works. Six and Seven lost the same number of correct matches
in every paired trial.

| Correct matches lost per order vs Score | All answers | Some hidden |
| ---: | ---: | ---: |
| 0 | 75 | 4 |
| 1 | 25 | 44 |
| 2 | 0 | 47 |
| 3 | 0 | 5 |

All losses came from the Address. With all answers available, Seven
added 15 to 19 lines over Score. With some hidden it added zero to
three. The five worst mixed orders lost three correct matches for
zero extra lines. No work lost a correct call against Six. The gains
over Six in the fixed table held in every alternative order, including
the global lists. The trials reuse the same queries and cannot estimate
an error probability for unseen works.

## Does the limit change what a reviewer sees?

Seven and Default selected exactly the same query IDs in all 72 fixed
lists and 4,700 lists with alternative tie orders, counting empty lists.
The fixed check covers 22 works in three conditions and two pooled
lists per panel. Each alternative covers the present and mixed lists
for those works and three global lists. Order within a list can still
differ, as it did for the two syncretistic hymns and *Righteous Sufferer II*
with answers present. A shorter budget could change membership. A
[synthetic eight-point gap](../../tests/test_seven_points.py) shows
how equal counts can hide different selections.

For the fixed lists we also enumerated legal exchanges at the cutoff.
The next firsts can replace only the last selected repeats, in sequence,
until the original gap exceeds seven. Keeping at least the Score correct
count in each queue allowed at most 85 lines present, 80 mixed and 20
global on the primary panel. Seven reached the present and global
bounds. In mixed, one of the four legal selections in the Address lost
precision. Seven chose it. [Five](../five-points/result.md) reached
the same 80 lines without that loss in the original order.

## Data, controls and limits

We reused the [BF-24 exclusions](../batch-transfer/plan.md),
[development panel](../row-diversity/plan.md) and [source credits](../../SOURCES.md).
We held out whole provenance groups and excluded modern restorations,
catalogue hints and uncertain placements. We preserved line boundaries
and gaps. Withdrawal removed all readings of the answer from candidates
and neighboring context. No outside counterpart meant no eligible query.

| Panel | Retained centers | Eligible queries | Masked in mixed | Correct before truncation, present | Answer row withheld, alerts / reviews | XI only, alerts / reviews |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works | 2,300 | 1,325 | 653 | 634/728 | 251 / 101 | 74 / 20 |
| Later tablets | 738 | 502 | 260 | 229/256 | 68 / 33 | 41 / 20 |
| Development | 2,607 | 1,884 | 946 | 905/996 | 327 / 117 | 121 / 20 |

With every query’s answer row withheld or only Gilgameš XI available,
all selected matches were wrong by construction. Changing the order
does nothing to suppress those alerts. The reported gains concern
recovery of known alignments. A specialist must assess new attributions.

Seven is the smallest tested limit that reproduced Default membership
throughout these lists. Six already matched it in the mixed condition.
A useful next test would compare Five with Seven using one incomplete
reference shared by all queries for a work and fresh labels. The single
extra line in the primary panel gives little evidence for generalization.

## Reproduction

We followed the [plan](plan.md) on main at 06d0b43. We reproduced BF-31
before scoring. The two studies now share the [same evaluator](../../six_points.py).
Its six-point CLI output remained byte-for-byte identical. A separate
calculation using direct pair intersections, adjacent swaps and enumeration
of legal selections agreed on all ten rankings, bounds, replacements,
membership comparisons and paired losses. This checks the calculation
on the same evidence. Production search is unchanged.

CPython 3.14.6 passed 262 tests and six README examples. Use Python 3.9
or later and curl. The scripts verify the pinned input hashes. Keep the
source files outside Git.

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
python seven_points.py "$folder"
```
