# BF-26 · A one-point limit keeps five of 18 additional rows

**23 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../one_point.py)**

With up to 20 reviews per work on the ten-work BF-24 panel, the
one-point rule covered **72 distinct correct rows** at **122 correct
calls in 131 reviews (93.1%)**. Score order covered 67 rows, equal
scores alone 69 and the current batch default 85. All 67 original
rows stayed in view. The rule kept **5/18 (27.8%)** of the default's
additional rows. This was the maximum for the specified stable moves
and fixed tie order. The partial-gain prediction passed. Full retention
failed.

With some answers missing, the one-point rule kept 103/122 correct
and 78 rows. It avoided the default's one extra error and gave up
both of its extra rows. The production search is unchanged. This
branch runs independently of [the BF-25 study](https://github.com/weals-theater/babylon-fragments/pull/25).

## What can move?

All four orders start with two-sided confirmations. One qualifying
top reading must match at least one visible pair on each immediately
adjacent line, in order. The entire unconfirmed suffix stays fixed.

- **Score** uses descending central score and ascending opaque query
  ID. Mark the first call for each predicted reference work and row
  once, before moving anything. All later calls there are repeats.
- **Tie** lets a first pass confirmed repeats at the same score.
- **One** also lets it pass repeats one point higher. A first scoring
  seven can pass an eight, even if another repeat intervenes. It
  cannot pass a nine. The sort subtracts one from a repeat's priority
  and favors firsts on adjusted ties. Original scores stay intact.
- **Default** puts all confirmed firsts ahead of all confirmed repeats.

Each method preserves order within firsts and within repeats. We
compare known editorial locations. The ranker never sees answers.

## Coverage and precision

The first column of fractions applies to Score, Tie and One. These
three gave the same correct counts in every work. The second shows
Default. The last four columns count distinct correctly located rows.
Global pools the present searches before applying one 20-call budget.
Present and mixed apply a separate budget to each reference work.

| Panel | One correct / reviewed | Default correct / reviewed | Score rows | Tie rows | One rows | Default rows |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | 122/131 | 122/131 | 67 | 69 | 72 | 85 |
| Ten works, mixed | 103/122 | 102/122 | 78 | 78 | 78 | 80 |
| Ten works, global | 20/20 | 20/20 | 10 | 10 | 14 | 20 |
| Later tablets, present | 46/50 | 46/50 | 22 | 22 | 25 | 32 |
| Later tablets, mixed | 40/47 | 40/47 | 30 | 30 | 32 | 32 |
| Later tablets, global | 20/20 | 20/20 | 10 | 10 | 12 | 20 |
| Development, present | 151/154 | 151/154 | 81 | 81 | 91 | 109 |
| Development, mixed | 134/150 | 134/150 | 96 | 103 | 104 | 113 |
| Development, global | 20/20 | 20/20 | 10 | 12 | 16 | 20 |

For every fixed comparison, One kept every correct row in Score.
All its additional rows were among Default's gains. The three later
tablets gained rows only in Creation II, three present and two mixed.
In development, Creation I, Righteous Sufferer I and Bullussa-rabi’s
Hymn to Gula gained 2, 2 and 6 rows present and 4, 2 and 2 mixed.
All remaining works in these panels had zero change against Score.

## Where the five rows came from

| Ten works, present | Correct / reviewed | Score rows | Tie rows | One rows | Default rows | One gained |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Elevation of Babylon | 4/7 | 2 | 2 | 2 | 2 | 0 |
| Adapa | — | 0 | 0 | 0 | 0 | 0 |
| Dialogue of Pessimism | 15/20 | 9 | 9 | 9 | 9 | 0 |
| Ox and Horse | — | 0 | 0 | 0 | 0 | 0 |
| Marduk’s Address to the Demons | 20/20 | 11 | 12 | 13 | 20 | 2 |
| Queen of Nippur | 19/20 | 11 | 11 | 11 | 11 | 0 |
| Ištar 2 | 4/4 | 2 | 2 | 2 | 2 | 0 |
| Syncretistic Hymn to Marduk | 20/20 | 11 | 11 | 11 | 11 | 0 |
| Syncretistic Hymn to Gula | 20/20 | 10 | 10 | 11 | 17 | 1 |
| Maqlû I | 20/20 | 11 | 12 | 13 | 13 | 2 |

The mean gain was 0.625 rows with zero change in correct calls
across the eight works with suggestions. Two works had no eligible
queries. In the mixed panel no queue admitted even one replacement
at the cutoff under the one-point limit. The Address kept 20/20
correct and 17 rows, compared with 19/20 and 19 rows under Default.
The unchanged mixed precision follows from the fixed membership.

## Could another legal choice have done better?

Keeping both internal orders fixed means every changed prefix must
exchange its last few repeats for the next few firsts. Consider taking
one more first each time. The highest score among the displaced repeats
can only increase or stay fixed. The incoming first's score can only
decrease or stay fixed. When their gap exceeds one, every larger exchange
would violate the rule. If the gap is at most one, all required crossings
are legal.

Only after ranking, we evaluated every such prefix including no moves.
We counted the most distinct correct rows among those with at least
the original number of correct calls **in each queue**. One attained
that bound in every fixed comparison. This calculation uses the
answers and serves only to check the limit. It says nothing about
other ways of breaking ties or changing the order within either group.

## Alternative tie orders and risk

We repeated the comparison with the [100 paired BF-23 ID orders](../row-diversity/plan.md).
Each range gives the net gain in correct rows over the corresponding
Score order. The last two columns count orders with fewer correct
calls than Score out of 100.

| Panel | Tie gain | One gain | Default gain | One declines | Default declines |
| --- | ---: | ---: | ---: | ---: | ---: |
| Ten works, present | 0 to +3 | +3 to +6 | +15 to +19 | 0 | 25 |
| Ten works, mixed | 0 | 0 | 0 to +3 | 0 | 96 |
| Ten works, global | 0 | +4 | +10 | 0 | 0 |
| Later tablets, present | 0 to +1 | +3 to +4 | +10 to +11 | 0 | 0 |
| Later tablets, mixed | 0 | +2 | +2 | 0 | 0 |
| Later tablets, global | 0 to +1 | +2 to +3 | +10 to +11 | 0 | 0 |
| Development, present | 0 to +1 | +10 to +11 | +28 to +29 | 0 | 0 |
| Development, mixed | +1 to +7 | +2 to +8 | +11 to +17 | 0 | 0 |
| Development, global | 0 to +2 | +4 to +6 | +8 to +10 | 0 | 0 |

The paired change in correct calls was zero throughout for Tie and
One, including individual works. For Default it ranged from −1 to 0
in the ten-work present panel and −3 to 0 in mixed. All declines came
from the Address. All other comparisons showed zero change.

The same dependent readings recur under each tie order. Future
precision can fall. In a [synthetic failure case](../../tests/test_one_point.py),
a confirmed error scores three, one point below correct repeats.
The rule admits it and reduces correct calls from 20 to 19. A
next check could withhold the same set of complete rows from the
reference pool for all queries in each work.

## Inputs, controls and reproduction

We followed the plan without tuning. See the [BF-24](../batch-transfer/result.md)
and [BF-23](../row-diversity/result.md) screens, [source terms](../../SOURCES.md)
and [BF-25 reference results](https://github.com/weals-theater/babylon-fragments/blob/9f6f33a996a974e55d2830b42a354d3a095f98fa/studies/equal-scores/result.md).
The three panels retained 2,300, 738 and 2,607 centers. Respectively
1,325, 502 and 1,884 had a counterpart outside the query provenance.
Before truncation, 634/728, 229/256 and 905/996 suggestions were correct.
We preserved gap boundaries and retained only the original eligible
copies. The mixed mask withdrew the correct row and its use as context
for 653, 260 and 946 queries separately. The test measures location
within known works. It cannot estimate identification of unknown texts
across a catalogue.

With every answer row withdrawn, all methods gave 251, 68 and 327
alerts, with 101, 33 and 117 reviews. With only Gilgameš XI available,
74/1,325, 41/502 and 121/1,884 queries triggered an alert. Each XI list
had 20 reviews. All reviewed calls were wrong by construction.
Reordering cannot prevent these alerts. Assessing genuine textual
parallels requires specialist review.

Separate pair intersections, adjacent swaps and enumeration of legal
prefixes reproduced all panels and paired ranges on the same displays.
We ran the README examples, 208 tests and previous main-branch study
checks on CPython 3.14.6. Use Python 3.9 or later and curl. Keep
downloads outside Git. Input hashes and earlier results are checked
by the script.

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
python one_point.py "$folder"
```
