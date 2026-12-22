# BF-18 · Two short matches that looked complete

**22 December 2026 · Exploratory · [Plan](plan.md) · [Diagnostics](../../review_diagnostics.py)**

Both missed Gilgameš XII alerts matched **every visible pair in the
query**. Removing the answer broke a tie and left an apparently unique
winner. Restoring the correct row gave the same score as that winner
in both cases. The queries and the winning rows were distinct.

The [review flag](../../README.md#review-a-weak-match) warns about a
particular weakness. It marks a two-pair match with low coverage on
both sides and overlapping evidence. An unmarked result still needs
review. When all
surviving evidence comes from a short run, complete coverage can still
pick the wrong location.

## Why the two alerts escaped

| Structural count | Three-sign run | Four-sign run |
| --- | ---: | ---: |
| Distinct pairs in query | 2 | 3 |
| Distinct pairs in top reading | 4 | 3 |
| Shared pairs | 2 | 3 |
| Best different row with answer absent | 1 | 1 |
| Matching pairs exclusive to the winner | 1 | 1 |
| Score of the restored answer | 2 | 3 |
| Tied rows after restoration | 2 | 2 |

**Three signs.** The two pairs shared the middle sign. They covered
2/2 of the query and 2/4 of the top reading. Even exactly one half
protects a reading. Removing just the coverage requirement would have
flagged this match.

**Four signs.** The three pairs covered 3/3 on both sides. Two outer
pairs used separate positions, but both occurred elsewhere. Only the
middle pair was exclusive and it touched both neighbors. The evidence
therefore failed the separate-positions test. The score of three and
full coverage each independently prevented a warning. This refutes the
prediction that both winners scored two.

Neither case repeated a pair within a reading. Each had a single
qualifying top reading. Returning the answer restored another occurrence
of the exclusive pair and a shared run of the same length. A tie across
rows leaves the study without a unique suggestion. The CLI continues to
show tied results. These structural counts cannot tell whether there
was a common phrase, a genuine parallel or chance agreement.

## What broader warnings would cost on XII

We held the winners fixed. Each cell counts **warnings**, with the
denominator in the header. The two affected alerts are included in
the nine alerts with a missing row. The missing-work search used Ištar.

| Warning conditions | Correct / 5 | Wrong / 7 | Missing row / 9 | Affected / 2 | Missing work / 1 |
| --- | ---: | ---: | ---: | ---: | ---: |
| BF-17 overlap rule | 1 | 0 | 0 | 0 | 0 |
| Ignore the score requirement | 1 | 0 | 0 | 0 | 0 |
| Ignore coverage | 5 | 2 | 3 | 1 | 0 |
| Ignore separate positions | 1 | 0 | 0 | 0 | 0 |
| Require overlap alone after exclusivity | 5 | 2 | 4 | 2 | 1 |

Overlap alone would catch both misses and warn on all five correct
suggestions. We kept the original rule as a review aid. It cannot
identify all wrong matches. Two cases and five correct suggestions
give little precision. A useful next test would ask whether another
independently preserved line can resolve these ties on unseen works.

## Behavior in the matcher

[match.py](../../match.py) now adds a `review` field to top hits on a
flagged row. The [implementation](../../match_review.py) uses the
searchable pool only. A one-pair rival can invalidate exclusivity below
the display cutoff. Copies on one row share a decision, and distinct
readings never pool their pair scores. The warning does not suppress
any suggestion. Use `--no-review` or `review=False` for the previous
schema. Only single-line data were evaluated here.

As a software regression check we also compared the matcher at
`84ae6d3` with both output modes on the three [BF-17](../weak-pair-veto/result.md)
searches for each of 1,884 queries. All 5,020 hits across 5,652 searches
retained their IDs, order, scores and evidence. There were 149 flagged
searches and 171 flagged top readings. The flag reproduced the earlier
34 correct and nine wrong warnings with the answer present, 67 with
the row missing and 39 with the work missing. These are repeated
measurements on the earlier panel.

## Inputs and reproduction

We used the [pinned XII and Ištar displays](../pair-support/plan.md)
under the [eBL credits and terms](../../SOURCES.md#bf-09--two-works-three-displays).
The strict XII screen retained 137 of 252 readings after two non-Library
records, 104 short readings and nine further spanning readings. Of these,
37 readings on 18 rows had an eligible counterpart outside their provenance.
We held out whole provenances including related pieces, checked museum
stems and retained rejected items as gaps. The earlier Ištar control
kept 219 readings after one omission and 76 short records.

The study checks all 111 searches against the prior decision rule and
compares annotated and original output. Only the evaluator uses the
withdrawn row to identify deletion-induced alerts. We followed the
fixed plan and added a count of repeated pairs to interpret the runs.
A separate calculation directly intersected pairs and scanned matching
runs. It reproduced both profiles and every warning count on the same
inputs. Independent labels and specialist assessment remain outstanding.

Run from the checkout with CPython 3.9 or newer. Both README examples
and 147 tests passed on CPython 3.14.6. Keep downloads outside Git.
A changed snapshot requires a separately versioned check.

```sh
set -eu
folder=$(mktemp -d)
base=https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw
curl -fsSL --compressed "$base/Standard_Babylonian_XII.json" -o "$folder/XII.json"
curl -fsSL --compressed 'https://www.ebl.lmu.de/api/texts/L/1/8/chapters/Standard%20Babylonian/-/display' -o "$folder/ishtar.json"
python match.py
python match.py --minimum 3
python match.py review-example.json
python match.py review-example.json --no-review
python -m unittest discover -s tests -v
python review_diagnostics.py "$folder"
```
