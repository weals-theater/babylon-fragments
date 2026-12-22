# BF-19 · Neither Gilgameš XII alert had comparable neighbors

**22 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../neighbor_context.py)**

The prediction failed. Checking the previous and following lines rejected
**neither of the two false alerts** from [BF-18](../review-flags/result.md)
and cost **one of five correct suggestions**. Requiring positive evidence
even when neighbors were unavailable removed both alerts and **all five**
correct suggestions. Neither restored tie could be resolved. We left
the matcher and its review flag unchanged.

## Why the two comparisons failed

The table counts distinct visible pairs on the **previous / following**
numbered line of each manuscript. These are line lengths in pair types
before the two-pair eligibility screen. They do not measure agreement.
We added this length audit after scoring to explain missing comparisons.
The JSON field `before_screen` lists query, restored answer and rival
in that order. No line identifiers or readings are exported.

| Central match | Query | Restored answer | Wrong winner |
| --- | ---: | ---: | ---: |
| Three signs | 1 / 1 | 4 / 4 | 1 / 8 |
| Four signs | 0 / 4 | 0 / 0 | 0 / 0 |

In the first case neither query neighbor qualified. In the second, the
following query line qualified, but neither candidate had even one pair
on either side. Every shared count in these two comparisons is unknown
(`null`), including after the answer returned. The central scores still
tied 2–2 and 3–3. Lowering the required **agreement** to one pair on
the same eligible lines could not create a comparison.

## Counts on XII

We fixed the single-line winners with an exclusive matching pair.
The two affected alerts are a subset of the nine alerts after row removal.
They gained exclusivity only because the answer was missing. The searches
with and without the answer measure different risks.

| Search outcome | Baseline | Supported | Unknown | Rejected | Lost if support required |
| --- | ---: | ---: | ---: | ---: | ---: |
| Correct with answer | 5 | 0 | 4 | 1 | 5 |
| Wrong with answer | 7 | 0 | 2 | 5 | 7 |
| Missing row | 9 | 0 | 4 | 5 | 9 |
| Affected subset | 2 | 0 | 2 | 0 | 2 |
| Missing work | 1 | 0 | 0 | 1 | 1 |

For each qualifying top reading, compare previous with previous and
following with following. Any one comparison sharing at least two distinct
pairs supports the suggestion. Reject only if every qualifying reading
has a comparable direction and none supplies support. Keep unknown cases
in the primary check. The last column adds unknowns to rejections.
A one-pair agreement requirement kept all five correct calls while
removing three of seven wrong calls and three of nine missing-row alerts.
Reversing the direction at two pairs gave the same totals as normal order
on XII. This small sample gives little evidence about line order by itself.

## Transfer and controls

The table counts **rejections**. Each numerator and denominator refers
to one search outcome. The reversed control swaps the reference directions.
A change of direction can also change which neighbors are available.

| Check | Correct lost | Wrong removed | Missing row | Affected subset | Missing work |
| --- | ---: | ---: | ---: | ---: | ---: |
| XI, ordered | 2/54 | 2/5 | 3/12 | 1/5 | 9/14 |
| XI, require support | 40/54 | 5/5 | 12/12 | 5/5 | 14/14 |
| XI, one pair | 2/54 | 1/5 | 2/12 | 1/5 | 9/14 |
| XI, reversed | 16/54 | 3/5 | 5/12 | 1/5 | 9/14 |
| Nine works, ordered | 139/905 | 40/91 | 171/327 | 108/191 | 53/121 |
| Nine works, require support | 484/905 | 90/91 | 318/327 | 184/191 | 121/121 |
| Nine works, one pair | 81/905 | 38/91 | 158/327 | 98/191 | 51/121 |
| Nine works, reversed | 520/905 | 39/91 | 170/327 | 107/191 | 50/121 |

In the nine works, ordered neighbors supported **421** correct calls
and reversed neighbors supported **seven**. Even in order, 345 correct
calls were untestable. Seven affected alerts had positive support, six
in Righteous Sufferer I alone. Agreement can reflect a repeated passage.

| Work | Queries with a neighbor | Correct lost | Affected removed |
| --- | ---: | ---: | ---: |
| Creation I | 463/593 | 48/267 | 23/39 |
| Erra I | 130/174 | 11/81 | 8/18 |
| Descent of Ištar | 62/66 | 11/36 | 3/3 |
| Theodicy | 18/29 | 2/12 | 1/2 |
| Righteous Sufferer I | 244/293 | 24/188 | 37/54 |
| Counsels of Wisdom | 124/149 | 15/42 | 3/3 |
| Prayer to Šamaš | 15/198 | 0/75 | 0/17 |
| Prayer to Nabû | — | — | — |
| Hymn to Gula | 318/382 | 28/204 | 33/55 |

The first column measures query-side availability alone. Šamaš had no
comparable winners. Nabû had no eligible queries. Shared rows, witnesses
and the uneven mix of works limit precision. These are repeated measurements
on public editorial alignments. A different location can still preserve
a real parallel. Specialist review and independently held labels are
outstanding. A focused follow-up could admit short neighbors separately
while keeping the central search fixed.

## Data and checks

We reused the [BF-09 displays](../pair-support/plan.md), [BF-15 inputs](../withdrawal-across-works/inputs.json)
and [credits and terms](../../SOURCES.md). The [earlier exclusions](../withdrawal-across-works/result.md)
leave 2,607 readings, 1,884 queries on 630 rows and 1,374 queries with
a usable neighbor. XI retained 506 of 1,122 readings, 106 queries on
42 rows and 55 with a neighbor. XII retained 137 of 252 readings,
37 queries on 18 rows and 28 with a neighbor. We held out whole
provenances and checked museum stems. The absent-work controls used
506 XI readings for the nine works and 219 Ištar readings for both
Gilgameš tablets. Spanning Ištar readings remained searchable as centers
only. We scored 6,081 searches in total.

The [numbering rule](plan.md) requires immediate consecutive numbers
in the same manuscript and labeled section. It cannot establish physical
adjacency, particularly on [XII without face labels](../gilgamesh-margin/plan.md).
The code never derives query context from editorial row order. Rejected
words remain boundaries. A withdrawn reference cannot supply a neighbor.
Tied readings never pool their pairs. We followed the fixed comparisons.
A separate implementation using the same literal and break screens
intersected pairs directly and reproduced the counts by work and both
eligible neighbor profiles.

Run from the checkout with CPython 3.9 or newer and curl. On CPython
3.14.6 the README examples and 163 tests passed. Keep downloads outside
Git. Changed snapshots require a separately versioned check.

```sh
set -eu
folder=$(mktemp -d)
base=https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw
for tablet in XI XII
do
  curl -fsSL --compressed "$base/Standard_Babylonian_$tablet.json" -o "$folder/$tablet.json"
done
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
python match.py review-example.json
python match.py review-example.json --no-review
python -m unittest discover -s tests -v
python neighbor_context.py "$folder"
```
