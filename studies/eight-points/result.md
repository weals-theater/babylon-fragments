# BF-33 · Eight points bring some lines forward in the same top 20

**23 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../eight_points.py)**

On ten works with up to 20 reviews each, Eight kept **all 85 distinct
lines and 122/131 correct matches** found at Seven. No match left or
entered a review list. With some answers hidden, both limits covered
**80 lines at 102/122 correct**. The one lost match relative to score
order persisted. Both predictions held.

The order mattered to a reader who stopped early. In the *Syncretistic
Hymn to Gula*, the first ten suggestions at Seven pointed to nine
different correct lines. At Eight they pointed to ten. All ten matches
were correct either way. By the twentieth suggestion both limits had
covered the same 17 lines.

## Why the full lists stayed the same

We kept the [batch search](../../README.md#review-a-batch-of-line-searches)
winners. Score puts calls confirmed on both adjacent lines first, then
sorts by descending central pair count and ascending opaque ID within
each group. A confirmed call is a first if its predicted work and row
have not appeared earlier. Eight lets a first pass a repeat up to eight
original points stronger. A first scoring two can now pass a repeat scoring ten,
but a repeat scoring eleven still stays ahead. Firsts keep their relative order, as do repeats. The
unconfirmed suffix stays fixed. Labels enter only after ranking.

The [previous study](../seven-points/result.md) found that Seven and
the unrestricted Default already selected the same query IDs. At a
fixed cutoff, a wider gap can only increase or preserve the number of
firsts selected. Default puts every confirmed first ahead of every
confirmed repeat, giving the maximum possible number. Once a limit
reaches that maximum, the two stable internal orders determine exactly
which calls are selected. **Widening the gap further cannot change that
set** for the same input, tie order and cutoff. The order within the
set can still change. A different budget or reference can change where
this happens.

## Full review lists

A correct match counts a query and work. A distinct line counts a
correctly located work and row once, even if several queries find it.
Present and mixed use up to 20 reviews per work. Mixed hides the
answer for a fixed subset of queries. Global uses one pooled top 20
with answers available. The last column counts correct matches that
left and entered when moving from Score to Eight.

| Panel | Score correct | Eight correct | Score lines | Seven lines | Eight lines | Correct out / in vs Score |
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

Against Seven and Default, Eight gained and lost zero lines, with
zero correct exits and zero entrants in every list. We checked the
actual membership in 72 fixed lists and 4,700 lists under alternative
tie orders. These counts include 10 and 600 empty lists respectively.
We tested three conditions per work, plus the pooled present and
XI-only lists in each panel. Each of the [100 paired ID orders](../row-diversity/plan.md)
covers present and mixed lists for 22 works and three global lists.
We kept masks fixed and marked firsts again for each order.

## What changes if the reviewer stops early?

For a list of length *n*, we compared the first 1 through *n* − 1
suggestions separately. Each comparison uses the same work and cutoff.
A changed position means a different query at that rank. A gain means
more distinct correct lines by that cutoff. Several cutoffs can reflect
the very same line moving earlier.

| Work with answers present | Positions changed vs Seven | Shorter lists with more lines vs Seven | Shorter lists with fewer lines vs Default |
| --- | ---: | ---: | ---: |
| Syncretistic Hymn to Marduk | 6 | 4/19 | 3/19 |
| Syncretistic Hymn to Gula | 8 | 6/19 | 3/19 |
| Righteous Sufferer II | 5 | 4/19 | 0/19 |

Only the two hymns changed order among the primary works. In total,
**14 of 131 positions changed**. Eight improved coverage at **10 of
123 shorter cutoffs** and reduced it at none relative to Seven.
Default still covered more lines than Eight at six of the 123 cutoffs.
In the later-tablet panel, four of 47 shorter lists improved over
Seven, all in *Righteous Sufferer II*. No shorter list gained or lost
a correct match relative to Seven or Default. These counts held under
all 100 alternative orders. No mixed, global or development list
changed order against Seven.

Comparing with Score gives a different warning. In the fixed *Dialogue
of Pessimism* list, Eight had three correct matches in the first four
slots where Score had four. By the fifth slot the counts were four
and five. That loss disappeared by the twentieth slot. Even identical
full-list totals can conceal an early error.

## Errors and limits

Under the original mixed mask, three correct repeats left the Score
lists. Two correct matches for new lines and one incorrect match took
their places. The error was in *Marduk’s Address to the Demons* even
though the incoming answer was available. It [first appeared at six
points](../six-points/result.md#which-errors-did-the-sixth-point-introduce).
Seven and Eight lost the same number of correct matches against Score
in every paired order. All full-list losses were in the Address.

| Correct matches lost vs Score | Orders with all answers | Orders with some hidden |
| ---: | ---: | ---: |
| 0 | 75 | 4 |
| 1 | 25 | 44 |
| 2 | 0 | 47 |
| 3 | 0 | 5 |

We enumerated the stable selections permitted by the eight-point gap.
Requiring at least the Score correct count per fixed list allowed up
to 85 primary lines with answers present, 80 mixed and 20 global.
Eight reached 80 mixed lines by taking the one unsafe selection among
four in the Address. [Five](../five-points/result.md) reached 80 while
preserving 103/122 in the fixed order.

## Data and controls

We used the [BF-24 screens](../batch-transfer/plan.md), [development
sample](../row-diversity/plan.md) and [recorded source terms](../../SOURCES.md).
We held out whole provenance groups, excluded uncertain placements,
kept gaps and boundaries, and withheld restorations and catalogue clues.
An eligible center needed an outside counterpart at its row. Adapa
and Ox and Horse had none. Withdrawal removed every reading of an
answer from both reference centers and immediate context.

| Panel | Centers | Eligible queries | Masked in mixed | Correct before cutoff, present | Row withdrawn, alerts / reviews | XI only, alerts / reviews |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works | 2,300 | 1,325 | 653 | 634/728 | 251 / 101 | 74 / 20 |
| Later tablets | 738 | 502 | 260 | 229/256 | 68 / 33 | 41 / 20 |
| Development | 2,607 | 1,884 | 946 | 905/996 | 327 / 117 | 121 / 20 |

All reviews in the two absence controls were wrong by construction.
These are repeated checks of known editorial alignments. The tie
orders and shorter lists share evidence. The improvement came from
two primary works and cannot predict performance on a new work.
A next test could use a shared incomplete reference per work and fresh
labels to see whether early gains persist without more wrong matches.

## Reproduction

We followed the [plan](plan.md) from e347eda. BF-32 reproduced before
scoring. The [shared evaluator](../../six_points.py) now tracks order
only when requested. Both prior CLI outputs reproduced byte for byte.
A separate calculation used direct sign-pair intersections, adjacent
swaps and separate counts at each cutoff. It agreed on all eleven rules,
selection bounds, gains, losses and rank changes. Production search
remains unchanged.

CPython 3.14.6 passed 271 tests and six README examples. Use Python 3.9
or later and curl. Keep the hash-checked inputs outside Git.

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
python eight_points.py "$folder"
```

To check the shorter examples using the same folder, print aggregate
counts by work, cutoff and rule. The two counts are distinct correct
lines and correct matches.

```sh
python - "$folder" <<'PY'
import sys
from pathlib import Path
from batch_transfer import load
from eight_points import BF33
from six_points import locations, orders, searches
panels, control, _ = load(Path(sys.argv[1]))
groups = searches(panels, control)
for work, budget in (("gula2", 10), ("gula2", 20), ("dialogue", 4), ("dialogue", 5)):
    batch = groups[work]["present"]
    ranked = orders(batch.hits, study=BF33)
    for rule in ("score", "seven", "eight", "default"):
        found = locations(ranked[rule][:budget], batch.correct)
        print(work, budget, rule, len(set(found)), len(found))
PY
```
