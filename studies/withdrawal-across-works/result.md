# Hiding the correct row made wrong matches look distinctive in eight works

**BF-15 · 22 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../withdrawal_across_works.py)**

All eight works with eligible queries reproduced the [Gilgameš XI
effect](../exclusivity-withdrawal/result.md). In each, hiding the answer
made a pair look exclusive to a wrong location on at least two different
query rows. The ninth work, the Great Prayer to Nabû, has only Nineveh
Library witnesses. It provided no comparison across provenances.

Across 1,884 queries, the matcher suggested a single wrong row 400 times
when the correct row was missing. An exclusivity check retained 327 of
these alerts. **191 of 327 (58.4%)** passed only because deleting the
correct row removed the last competing occurrence of a matching pair.
The other 136 already had an exclusive pair. The rule rejected 73 alerts
under both ways of counting.

## What changed

The search was identical in both comparisons. We removed every copy of
the answer row before [ranking](../../match.py). Of 1,884 queries, 1,342
fell below two distinct shared pairs and 142 tied across top rows. For
each of the 400 unique winners, we asked if a pair shared by a top
reading appeared on that row alone. Even readings below cutoff could
disqualify a pair. Frozen counts included the removed row. Updated counts
omitted it. Only this count changed. No winner gained any matching signs.

| Work | Queries | Alerts | Frozen | Updated | Newly kept / alerts | Newly kept / updated | Affected query rows |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Creation I | 593 | 109 | 34 | 73 | 39/109 | 39/73 | 21 |
| Erra I | 174 | 37 | 17 | 35 | 18/37 | 18/35 | 13 |
| Descent of Ištar | 66 | 7 | 3 | 6 | 3/7 | 3/6 | 3 |
| Theodicy | 29 | 4 | 2 | 4 | 2/4 | 2/4 | 2 |
| Righteous Sufferer I | 293 | 75 | 17 | 71 | 54/75 | 54/71 | 27 |
| Counsels of Wisdom | 149 | 9 | 4 | 7 | 3/9 | 3/7 | 3 |
| Prayer to Šamaš | 198 | 45 | 22 | 39 | 17/45 | 17/39 | 9 |
| Prayer to Nabû | 0 | 0 | 0 | 0 | — | — | — |
| Hymn to Gula | 382 | 114 | 37 | 92 | 55/114 | 55/92 | 35 |
| **Pooled** | **1,884** | **400** | **136** | **327** | **191/400** | **191/327** | **113** |

The prediction required gains in at least two works. Eight met it, even
with the stronger requirement of two affected rows each. We counted a row
once per work, regardless of the number of readings. The 191 gains span
113 of 630 query rows. The rate varies substantially. For example,
the rule retained 71 wrong locations in Righteous Sufferer I and 54 of
them depended on deletion. In the Prayer to Šamaš, 17 of 39 did.

## Two checks on the interpretation

**An arbitrary deletion.** For each fixed winner, consider removing a
uniformly selected row other than the winner from the full outside pool.
A new acceptance requires deleting the sole rival row for a matching
pair. Count each possible deletion once per alert, including rows with
no matches in the denominator. Sum these per-alert probabilities, as
in [BF-13](../exclusivity-withdrawal/result.md). The expected gains were
0.340 for Creation, 0.173 for Erra, 0.047 for Ištar, 0.014 for Theodicy,
0.504 for Righteous Sufferer, 0.049 for Counsels, 0.165 for Šamaš and
0.368 for Gula. The sum before rounding was **1.661** to three decimals.

The correct row was selected by the query's editorial location and can
share its wording. Also, the winners were chosen after that row was
removed. This comparison holds each winner fixed. It cannot estimate how
often the winner would change if we reran a different search.

**An entirely different work.** Searching only the 506 strict Gilgameš XI
readings yielded 189 unique false alerts, 160 ties and 1,535 below cutoff.
Both frequency counts kept the same 121 alerts. No query changed its
decision. Row numbers from unrelated works never caused a deletion.

## Inputs and exclusions

We used the [nine pinned displays](inputs.json) under the [eBL credits
and terms](../../SOURCES.md#bf-15--nine-works-beyond-gilgameš). We reviewed
grouping notes and literal boundaries. The 160 Library entries plus 14 in
XI had distinct museum prefix and number combinations. We withheld
whole provenance groups, keeping known joins together. For Erra's
nonnumeric sigla we read provenance directly. Exact editorial labels such
as Babylon and Babylonia do not guarantee geographic independence.

Each reading appears in the first applicable exclusion column below.
We excluded Creation witness 75 because of alternative placements and
Gula witness 18 because the editor marks it for deletion following a
join to witness 14. We kept witness 14. Short readings include empty
ones and all others with fewer than two distinct visible pairs. The
break column counts remaining readings crossing a line or column break.
Rejected words and nonwords left explicit gaps. Only anonymous readings
entered scoring.

| Work | Records | Outside Library | Excluded witness | Omissions | Short | Break | Eligible | No outside counterpart |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Creation I | 1,593 | 191 | 6 | 6 | 773 | 2 | 615 | 22 |
| Erra I | 620 | 60 | 0 | 0 | 244 | 78 | 238 | 64 |
| Descent of Ištar | 296 | 0 | 0 | 1 | 76 | 72 | 147 | 81 |
| Theodicy | 853 | 151 | 0 | 1 | 398 | 118 | 185 | 156 |
| Righteous Sufferer I | 754 | 70 | 0 | 12 | 292 | 64 | 316 | 23 |
| Counsels of Wisdom | 703 | 100 | 0 | 3 | 381 | 0 | 219 | 70 |
| Prayer to Šamaš | 783 | 142 | 0 | 1 | 281 | 5 | 354 | 156 |
| Prayer to Nabû | 195 | 0 | 0 | 0 | 53 | 44 | 98 | 98 |
| Hymn to Gula | 821 | 16 | 7 | 7 | 355 | 1 | 435 | 53 |
| **Total** | **6,618** | **730** | **13** | **31** | **2,853** | **384** | **2,607** | **723** |

All eligible readings could serve as references. Only those with an
eligible counterpart on the same row outside their provenance became
queries. Ištar has 147 eligible readings here because the strict screen
drops 72 spanning readings retained in the earlier 219-reading control.

## Limits and reproduction

We followed the fixed plan without changing thresholds or substituting
works. A separate AI calculation used the same word and break screens,
intersected pair sets directly and enumerated all 56,526 possible
deletions. It matched each work's counts and exact expectation. Of these
choices, 219 would produce a gain. The two calculations share editions,
parsing rules and editorial locations. No independent labels were available.

These selected chapters vary in coverage. Theodicy, for example, supplied
only four alerts. Queries share witnesses and rows, and the pooled rate
weights heavily represented works more. It cannot estimate performance
on a new corpus. Frozen counts require access to withheld material. A
future test could fix frequencies from a separate edition before opening
a new search. A wrong location may still contain a genuine parallel.
Attribution and physical joins require specialist review.

Use CPython 3.14.6 and curl from the repository root. Both examples and
114 tests passed. The program checks file hashes, the manuscript split
and BF-13 before reporting results. A live display that has changed
requires a separately versioned run.

```sh
set -eu
folder=$(mktemp -d)
base=https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw
curl -fsSL --compressed "$base/Standard_Babylonian_XI.json" -o "$folder/XI.json"
python - "$folder" <<'PY'
import json, pathlib, subprocess, sys
folder = pathlib.Path(sys.argv[1])
panel = pathlib.Path("studies/withdrawal-across-works/inputs.json")
for key, meta in json.loads(panel.read_text(encoding="utf-8")).items():
    subprocess.run(["curl", "-fsSL", "--compressed", meta["url"],
                    "-o", str(folder / (key + ".json"))], check=True)
PY
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python withdrawal_across_works.py "$folder"
```
