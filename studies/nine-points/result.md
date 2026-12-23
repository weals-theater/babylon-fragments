# BF-34 · One line appears a place earlier at nine points

**23 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../nine_points.py)**

With up to 20 reviews per work, Nine retained **all 85 distinct lines
and 122/131 correct matches** found at Eight on ten Babylonian works.
When we hid some answers, both limits retained **80 lines and 102/122
correct matches**. In either condition zero correct matches left the
review lists and zero new ones entered.

The only change from Eight came in the *Syncretistic Hymn to Gula*
with answers available. Suggestions 15 and 16 exchanged places. The
first 15 suggestions now covered **15 different lines instead of 14**.
All 15 matches were correct at both limits. By suggestion 16 the two
lists covered the same lines again. Both reached 17 lines in 20 reviews.

## Where the order still matters

For a list of length *n* we examined each earlier stopping point from
1 to *n* − 1. The eight primary works with suggestions gave 131 reviews
and 123 such cutoffs. Adapa and Ox and Horse had only one retained
provenance each, so neither contributed a review. The table shows all
fixed cutoffs where coverage differed among Eight, Nine and unrestricted
Default. Every suggestion up to each of these cutoffs was correct.

| Syncretistic hymn | Reviews | Eight lines | Nine lines | Default lines |
| --- | ---: | ---: | ---: | ---: |
| Marduk | 9 | 8 | 8 | 9 |
| Marduk | 10 | 9 | 9 | 10 |
| Marduk | 11 | 10 | 10 | 11 |
| Gula | 15 | 14 | 15 | 15 |
| Gula | 16 | 15 | 15 | 16 |
| Gula | 17 | 16 | 16 | 17 |

Nine closed one of the six gaps [observed at Eight](../eight-points/result.md).
Default still covered one more line at the other five cutoffs. Nine
differed from Default at seven positions, 9–12 in the hymn to Marduk
and 16–18 in the hymn to Gula. No shorter list gained or lost a correct
match against Eight or Default. None of the mixed, global, later-tablet
or development lists changed order against either comparator.

Both predictions held. These cutoffs reuse the same suggestions.
The gain concerns how soon a known line appears.

## Full review lists

Score ranks calls confirmed on both adjacent lines first, then orders
each group by descending central pair score and ascending opaque ID.
Within the confirmed group, mark the first prediction for each work
and row before moving anything. Nine lets a first pass confirmed
repeats up to nine original points stronger. A two can pass an eleven
but must stay behind a twelve. Firsts and repeats keep their internal
orders. Unconfirmed calls stay fixed. Labels enter only after ranking.

We count correct query–work matches and distinct correct work–row
locations. Present and mixed allow up to 20 reviews per work. Mixed
withdraws answers for a fixed subset of queries. Global uses a single
present top 20 per panel. The last column counts correct calls leaving
and entering the selected set when moving from Score to Nine.

| Panel | Score correct | Nine correct | Score lines | Eight lines | Nine lines | Correct out / in vs Score |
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

At a fixed cutoff, widening the gap can only move firsts ahead of
repeats. Eight already selected as many firsts as Default in every
full review list. Since both internal orders are stable, this fixes the
membership at that cutoff. We checked IDs directly across 72 fixed
lists and 4,700 lists with alternative tie orders, including 10 and
600 empty lists respectively. Nine, Eight and Default selected the
same IDs throughout. All 18 extra lines over Score stayed in view in
the fixed primary present lists.

## Which errors remain?

The fixed mixed lists replaced three correct repeats with two correct
firsts and an error in *Marduk’s Address to the Demons*. The incoming
answer was available. This [loss first appeared at six points](../six-points/result.md#which-errors-did-the-sixth-point-introduce).
Nine cost one match against Score, with no further loss against Eight.
In the *Dialogue of Pessimism* with answers available, both limits had
three correct calls in the first four slots and four in the first five.
Score had four and five respectively. The difference disappeared by
the twentieth slot.

We kept the masks fixed and marked firsts anew in [100 paired ID
orders](../row-diversity/plan.md). Each trial used the same order for
every rule on the present, mixed and global lists. The number of earlier
cutoffs improved over Eight stayed at one and the number trailing
Default stayed at five. The following losses against Score were identical
for Eight and Nine in each trial. All full-list losses came from the
Address. No other work lost a correct call at the full budget.

| Correct matches lost vs Score | Orders with all answers | Orders with some hidden |
| ---: | ---: | ---: |
| 0 | 75 | 4 |
| 1 | 25 | 44 |
| 2 | 0 | 47 |
| 3 | 0 | 5 |

We enumerated legal selections at the fixed cutoff. Requiring at least
the Score correct count in each list allowed up to 85 lines present,
80 mixed and 20 global on the primary panel. Nine chose the one
selection among four in the mixed Address list that lost a correct
call. [Five](../five-points/result.md) reached the same mixed coverage
at 103/122 correct in the original order.

## Data and limits

We reused the [BF-24 screens](../batch-transfer/plan.md), [development
sample](../row-diversity/plan.md) and [source credits](../../SOURCES.md).
We held out whole provenance groups, excluded uncertain placements,
hid restorations and catalogue hints, and preserved gaps and boundaries.
A center needed a counterpart at its row outside its provenance.
Withdrawal removed every reading of that row from candidates and
adjacent context. The absent-work control offered only Gilgameš XI.

| Panel | Centers | Eligible queries | Masked in mixed | Correct before cutoff, present | Row withdrawn, alerts / reviews | XI only, alerts / reviews |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works | 2,300 | 1,325 | 653 | 634/728 | 251 / 101 | 74 / 20 |
| Later tablets | 738 | 502 | 260 | 229/256 | 68 / 33 | 41 / 20 |
| Development | 2,607 | 1,884 | 946 | 905/996 | 327 / 117 | 121 / 20 |

All reviews in the two absence controls were wrong by construction.
The evidence comes from known editorial alignments. One changed
cutoff in one hymn gives little evidence for generalization. The
alternative orders measure sensitivity on repeated material. A useful
next test would use one shared incomplete reference per work and
fresh labels to see whether early gains survive without extra errors.

## Reproduction

We followed the [plan](plan.md) from 1fe491e and reproduced BF-33
before scoring. The [existing evaluator](../../six_points.py) and
production search are unchanged. A separate calculation used direct
pair intersections, adjacent swaps and independent counts at each
cutoff. It agreed on all twelve rules, selected IDs, positions,
shorter lists, legal bounds and paired losses.

CPython 3.14.6 passed 279 tests and six README examples. Use Python
3.9 or later and curl. Keep the pinned inputs outside Git. The study
checks their hashes before scoring.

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
python eight_points.py "$folder"
python nine_points.py "$folder"
```

Use the same folder to check the fixed examples. The last two columns
give distinct correct lines and correct matches.

```sh
python - "$folder" <<'PY'
import sys
from pathlib import Path
from batch_transfer import load
from nine_points import BF34
from six_points import locations, orders, searches
panels, control, _ = load(Path(sys.argv[1]))
groups = searches(panels, control)
for work, budgets in (("erish", (9, 10, 11)), ("gula2", (15, 16, 17, 20)),
                      ("dialogue", (4, 5, 20))):
    batch = groups[work]["present"]
    ranked = orders(batch.hits, study=BF34)
    for budget in budgets:
        for rule in ("score", "eight", "nine", "default"):
            found = locations(ranked[rule][:budget], batch.correct)
            print(work, budget, rule, len(set(found)), len(found))
PY
```
