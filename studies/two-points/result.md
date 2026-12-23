# BF-27 · Two points keep eight extra rows but risk a wrong call

**23 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../two_points.py)**

In the ten-work panel, allowing a first occurrence to pass a repeat
up to two points stronger covered **75 distinct correct rows** at
**122 correct calls in 131 reviews (93.1%)**. That is eight more rows
than score order and three more than the one-point limit. All eight
belonged to the 18 additional rows covered by the unrestricted
default. The rule retained **8/18 (44.4%)** without losing any of
the original 67. The fixed comparison met the prediction.

The mixed result depended on how equal scores were ordered. With
the fixed IDs, coverage rose from 78 to 79 rows at 103/122 correct.
Of 100 other paired orders, 50 gained one row at unchanged precision.
The other 50 gained no rows and lost one correct call. The one-point
limit avoided that loss in all 100 orders. The production search
remains unchanged.

## What changes at two points?

All orders put two-sided confirmations first. One qualifying reading
must share a visible pair on both immediately adjacent lines in order.
Rank the confirmed group by descending central pair count, then
ascending opaque query ID. Mark the first occurrence of each
**predicted** work and row once. All other calls for it are repeats.

Score keeps this order. Tie, One and Two let a first pass repeats
at most zero, one or two original points stronger. A first scoring
two can pass a repeat scoring four but must stay behind a five.
The sort changes only priority. It preserves the order among firsts,
the order among repeats and the entire unconfirmed suffix. Default
places all confirmed firsts before any confirmed repeats.

The first fraction applies to Score, Tie, One and Two. The second
applies to Default. The final five columns count distinct correct
rows. Present and mixed take up to 20 per work. Global pools the
present searches before taking one top 20.

| Panel | Two correct / reviewed | Default correct / reviewed | Score rows | Tie rows | One rows | Two rows | Default rows |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | 122/131 | 122/131 | 67 | 69 | 72 | 75 | 85 |
| Ten works, mixed | 103/122 | 102/122 | 78 | 78 | 78 | 79 | 80 |
| Ten works, global | 20/20 | 20/20 | 10 | 10 | 14 | 15 | 20 |
| Later tablets, present | 46/50 | 46/50 | 22 | 22 | 25 | 26 | 32 |
| Later tablets, mixed | 40/47 | 40/47 | 30 | 30 | 32 | 32 | 32 |
| Later tablets, global | 20/20 | 20/20 | 10 | 10 | 12 | 15 | 20 |
| Development, present | 151/154 | 151/154 | 81 | 81 | 91 | 102 | 109 |
| Development, mixed | 134/150 | 134/150 | 96 | 103 | 104 | 111 | 113 |
| Development, global | 20/20 | 20/20 | 10 | 12 | 16 | 19 | 20 |

Two kept every correctly located row from Score and One in all
fixed comparisons. Every gain over Score was also a Default gain.
Correct counts matched Score in every individual work under Two.

## Which works gained?

| Ten works, present | Correct / reviewed | Score rows | One rows | Two rows | Default rows | Extra vs One |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Elevation of Babylon | 4/7 | 2 | 2 | 2 | 2 | 0 |
| Adapa | — | 0 | 0 | 0 | 0 | 0 |
| Dialogue of Pessimism | 15/20 | 9 | 9 | 9 | 9 | 0 |
| Ox and Horse | — | 0 | 0 | 0 | 0 | 0 |
| Marduk’s Address to the Demons | 20/20 | 11 | 13 | 14 | 20 | 1 |
| Queen of Nippur | 19/20 | 11 | 11 | 11 | 11 | 0 |
| Ištar 2 | 4/4 | 2 | 2 | 2 | 2 | 0 |
| Syncretistic Hymn to Marduk | 20/20 | 11 | 11 | 11 | 11 | 0 |
| Syncretistic Hymn to Gula | 20/20 | 10 | 11 | 13 | 17 | 2 |
| Maqlû I | 20/20 | 11 | 13 | 13 | 13 | 0 |

Eight works had calls. Averaged over them, Two gained one row per
work over Score and 0.375 over One. Only the Address gained in mixed,
from 17 to 18 rows at 20/20 correct. In the later tablets Creation II
accounted for all gains, four present and two mixed over Score.
In development, Creation I, Righteous Sufferer I and Bullussa-rabi’s
Hymn to Gula each gained seven rows present and five mixed over
Score. All other work-level changes were zero.

## Can precision fall?

Each of the [100 alternate ID orders](../row-diversity/plan.md)
uses the same keys for all five methods. Firsts are marked anew
each time. Masks stay fixed. The first two numeric columns show
paired net changes in correct rows under Two. The final three
count orders with fewer correct calls than Score.

| Panel | Two vs Score | Two vs One | One declines | Two declines | Default declines |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | +6 to +9 | +3 | 0 | 0 | 25 |
| Ten works, mixed | 0 to +1 | 0 to +1 | 0 | 50 | 96 |
| Ten works, global | +5 | +1 | 0 | 0 | 0 |
| Later tablets, present | +4 to +5 | +1 | 0 | 0 | 0 |
| Later tablets, mixed | +2 | 0 | 0 | 0 | 0 |
| Later tablets, global | +5 to +6 | +3 | 0 | 0 | 0 |
| Development, present | +21 to +22 | +11 | 0 | 0 | 0 |
| Development, mixed | +9 to +15 | +7 | 0 | 0 | 0 |
| Development, global | +7 to +9 | +3 | 0 | 0 | 0 |

Correct-call changes ranged from −1 to 0 for Two in mixed. For
Default they ranged from −1 to 0 present and −3 to 0 mixed on
the same ten works. Every decline came from the Address. All other
correct-call changes, including those under Tie, were zero.

After observing the losses we checked the calls entering and leaving
the Address top 20 under Two versus One. In all 50 declines, a wrong
confirmed call scoring two displaced a correct repeat scoring four.
The incoming query's answer was withdrawn in 34 orders and available
in 16. These are repeated orders of the same data. The 50/100 count
does not estimate the chance of an error in a new work. This extra
diagnostic did not change the rule or sample.

## Bound for the fixed ID order

Stable changes in membership can exchange only the last selected
repeats for the next unselected firsts. Each additional exchange
maintains or increases the largest original gap crossed. We evaluated
the unchanged set and then each larger exchange until the gap
exceeded two. We counted distinct correct rows only after ranking
and required at least the original number of correct calls in each
queue for the bound.

On the ten-work present panel the Address and Gula each admitted
four possible top sets, Maqlû three, and each other queue one.
In mixed, the Address alone admitted two sets. Under the fixed IDs
no legal set in any panel lost precision. Two reached the maximum
in every fixed queue, including 75 rows present and 79 mixed on the
primary panel. A different ID order can change which candidate is
first for a location and which sets are reachable.

## Evidence, controls and scope

We reused the [BF-24 screens and exclusions](../batch-transfer/result.md)
and [BF-23 panel](../row-diversity/result.md) with [existing source
credits](../../SOURCES.md). The three panels retained 2,300, 738 and
2,607 centers. Respectively 1,325, 502 and 1,884 had an eligible
counterpart outside the held-out provenance. The present searches
gave 634/728, 229/256 and 905/996 correct calls before truncation.
Gaps and witness exclusions remained fixed. In mixed, 653, 260 and
946 queries lost the entire answer row from reference centers and
context. Different queries can see different reference pools.

With every answer row withdrawn the panels gave 251, 68 and 327
alerts for 101, 33 and 117 reviews. Searching Gilgameš XI alone
gave 74/1,325, 41/502 and 121/1,884 alerts with 20 reviews each.
All selected calls were wrong by construction. Ordering alone
cannot remove alerts from the full list.

The study measures locations in known works. It reuses public
editorial alignments and dependent witnesses. A next test could
hold out the same reference rows for every query in a work and
compare both limits on new labels. Specialist review is required
for any proposed identification.

## Reproduction

The script adapts the [one-point experiment](https://github.com/weals-theater/babylon-fragments/blob/b5c6902bb384bd011f681af4bc5d4a8977e6be7e/one_point.py)
to run directly on the BF-24 main branch. The checks include
[BF-25](https://github.com/weals-theater/babylon-fragments/pull/25)
and BF-26 reference counts. Separate pair intersections, adjacent
swaps and enumeration of reachable selections reproduced the
results, including the 50 mixed declines. CPython 3.14.6 passed
208 tests, README examples and previous main-branch checks.
Use Python 3.9 or later and curl. Keep downloads outside Git.
The script checks the input hashes before use.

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
python two_points.py "$folder"
```
