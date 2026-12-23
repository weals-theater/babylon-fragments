# BF-25 · Equal scores preserve two of the 18 extra rows

**23 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../equal_scores.py)**

In the ten-work BF-24 panel, breaking ties in favor of new locations
covered **69 distinct correct rows**. Score order covered 67 and the
current batch default covered 85. All three located **122 of 131**
reviewed calls correctly. Both additional rows also appeared among
the default's gains. That retains **2/18 (11.1%)**. Even with the
answers known, no rearrangement confined to confirmed score ties
could have covered more than 69.

With some answers withdrawn the tie rule restored the one correct
call lost by the default, but kept **none of its two extra rows**.
The partial-gain prediction passed. Full retention failed. This
experiment leaves [batch search](../../match.py) unchanged.

## Comparison

All methods put two-sided confirmations first. **Score** orders
each group by decreasing pair count then opaque query ID. **Default**
puts the first proposal for every predicted work and row ahead of
all confirmed repeats. **Tie** does this only within a score and
remembers rows already seen at higher scores. **Reset** forgets them
at each score. The unconfirmed suffix stays in score order throughout.

The first three numeric columns after reviews count correct calls.
Reset had the same correct counts as Tie. The last five columns
count distinct correct rows. The ceiling applies only when scores
stay in order and unconfirmed calls stay fixed. Present and mixed
use up to 20 reviews per work. Global uses one present top 20 across
the separate known-work searches in that panel.

| Panel and budget | Reviews | Score correct | Default correct | Tie correct | Score rows | Default rows | Tie rows | Reset rows | Ceiling |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BF-24 ten works, present | 131 | 122 | 122 | 122 | 67 | 85 | 69 | 69 | 69 |
| BF-24 ten works, mixed | 122 | 103 | 102 | 103 | 78 | 80 | 78 | 78 | 78 |
| BF-24 ten works, global | 20 | 20 | 20 | 20 | 10 | 20 | 10 | 10 | 10 |
| Later tablets, present | 50 | 46 | 46 | 46 | 22 | 32 | 22 | 22 | 22 |
| Later tablets, mixed | 47 | 40 | 40 | 40 | 30 | 32 | 30 | 30 | 30 |
| Later tablets, global | 20 | 20 | 20 | 20 | 10 | 20 | 10 | 10 | 10 |
| BF-23, present | 154 | 151 | 151 | 151 | 81 | 109 | 81 | 81 | 81 |
| BF-23, mixed | 150 | 134 | 134 | 134 | 96 | 113 | 103 | 102 | 103 |
| BF-23, global | 20 | 20 | 20 | 20 | 10 | 20 | 12 | 12 | 12 |

In these fixed orders neither tie variant lost any correct row or
correct call relative to Score in any work. Every additional correct
row was also a Default gain. The largest gain for Tie was seven rows
in BF-23 mixed. Creation I gained three, Righteous Sufferer I two and
Bullussa-rabi’s Hymn to Gula two. Reset gained one fewer in Creation I.
The later tablets gained no rows under either tie rule.

## Why the gain is small

If all calls at a given score fit, reordering them cannot affect
membership. Only a confirmed tie spanning positions 20 and 21 can
change the selected set. The last column gives open places divided
by calls tied for those places. A dash means no such tie.

| BF-24 work, present | Correct / reviews | Score rows | Default rows | Tie rows | Slots / tied |
| --- | ---: | ---: | ---: | ---: | ---: |
| Elevation of Babylon | 4/7 | 2 | 2 | 2 | — |
| Adapa | — | 0 | 0 | 0 | — |
| Dialogue of Pessimism | 15/20 | 9 | 9 | 9 | — |
| Ox and Horse | — | 0 | 0 | 0 | — |
| Marduk’s Address to the Demons | 20/20 | 11 | 20 | 12 | 4/8 |
| Queen of Nippur | 19/20 | 11 | 11 | 11 | — |
| Ištar 2 | 4/4 | 2 | 2 | 2 | — |
| Syncretistic Hymn to Marduk | 20/20 | 11 | 11 | 11 | — |
| Syncretistic Hymn to Gula | 20/20 | 10 | 17 | 10 | 1/9 |
| Maqlû I | 20/20 | 11 | 13 | 12 | 4/8 |

The Address and Maqlû each gained one row. Gula already covered
the maximum possible with its one remaining slot. The mean change
was +0.25 rows and zero correct calls per work with suggestions.
In the mixed ten-work panel **no confirmed tie crossed the cutoff**.
Consequently every within-score method must review the same calls
as Score. The Address kept 20/20 correct and 17 distinct rows there.
Default covered 19 rows with 19/20 correct.

We computed the ceiling after ranking. Count the distinct correct
locations above the cutoff tie. Each open slot can add at most one
more, and only locations with a correct call inside the tie can be
added. Taking one correct call per new location up to that limit
attains the bound. Without a split tie, coverage is fixed. Only the
evaluator can use this calculation. The synthetic tests check it
against all 240 permutations of two small ties at each budget.

## Sensitivity and negative controls

Each range is the net change in distinct correct rows against Score
under 100 additional paired ID orders. The final columns count orders
with fewer correct calls than Score, each out of 100.

| Panel and budget | Default gain | Tie gain | Reset gain | Default declines | Tie declines | Reset declines |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| BF-24 ten works, present | +15 to +19 | 0 to +3 | 0 to +3 | 25 | 0 | 0 |
| BF-24 ten works, mixed | 0 to +3 | 0 | 0 | 96 | 0 | 0 |
| BF-24 ten works, global | +10 | 0 | 0 | 0 | 0 | 0 |
| Later tablets, present | +10 to +11 | 0 to +1 | 0 to +1 | 0 | 0 | 0 |
| Later tablets, mixed | +2 | 0 | 0 | 0 | 0 | 0 |
| Later tablets, global | +10 to +11 | 0 to +1 | 0 | 0 | 0 | 0 |
| BF-23, present | +28 to +29 | 0 to +1 | 0 to +1 | 0 | 0 | 0 |
| BF-23, mixed | +11 to +17 | +1 to +7 | 0 to +7 | 0 | 0 | 0 |
| BF-23, global | +8 to +10 | 0 to +2 | 0 to +2 | 0 | 0 | 0 |

Both tie variants changed correct-call counts by zero throughout.
Default changed them by −1 to 0 for the ten works with answers
present and −3 to 0 for mixed, with zero change elsewhere. The
same queries recur across orders. These frequencies describe
sensitivity to ordering. They cannot establish a future error rate.
In a synthetic counterexample, one wrong confirmed proposal for a
new row ties 20 correct repeats. Moving it up costs a correct call.

In table order by panel, withdrawing every answer row produced
251, 68 and 327 alerts, of which 101, 33 and 117 were reviewed.
Searching XI alone produced 74/1,325, 41/502 and 121/1,884 alerts.
Each XI queue supplied 20 reviews. All selected calls in either
negative control were wrong by construction. Reordering preserves
the entire set of suggestions.

## Evidence and scope

This is a reanalysis of the [BF-24 displays](../batch-transfer/inputs.json)
and [BF-23 displays](../withdrawal-across-works/inputs.json) using
[existing source terms](../../SOURCES.md). See [BF-24](../batch-transfer/result.md)
and [BF-15](../withdrawal-across-works/result.md) for record exclusions.
The panels respectively retained 2,300, 738 and 2,607 centers, with
1,325, 502 and 1,884 queries having an outside counterpart. Present
searches gave 634/728, 229/256 and 905/996 correct suggestions before
the cap. We used all works including empty queues. We kept the
registered provenance splits, gap markers and same-copy context.
The mixed mask withdrew the answer separately for 653, 260 and 946
queries, removing all reference copies of that row even when they
would have supplied context. Different queries can therefore see different reference pools.

A metadata recheck found one eligible center with a range of
manuscript line numbers in the earlier BF-23 Gula display. The
[original screen](../xi-split/plan.md) excludes explicit breaks in
the content. We kept the original sample and ID sequence. No such
center occurred in either BF-24 panel.

Precision here concerns selected editorial positions **within known
works**. The experiment cannot estimate unknown-work identification
across a library. Rows and witnesses recur. No independent new texts
or expert identifications enter this check. A separate direct
enumeration on the same displays reproduced the comparisons,
including the ceilings and the paired ranges. No plan changes.
A useful next test would bound the score drop allowed for a new row
and test that rule on a fresh, independently reviewed panel.

## Reproduction

Use Python 3.9 or later and curl. Keep all downloads outside Git.
The command stops on snapshot or baseline drift. We used CPython
3.14.6. All 207 unit tests and the README examples passed.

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
python equal_scores.py "$folder"
```
