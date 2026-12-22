# BF-21 · Both neighbors removed every observed error at a high cost

**22 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../two_sided_context.py)**

Requiring both neighbors to agree removed **91 of 91 wrong locations**
when the answer was present. It also discarded **663 of 905 correct
locations (73.3%)**. Compared with requiring either neighbor, the second
requirement eliminated five more errors and cost 276 more correct calls.
We kept the matcher and review flag unchanged.

Across the nine works, the two-sided rule removed all 191 alerts that
gained exclusivity when the answer was withdrawn. It met the planned
90% error reduction but exceeded the 50% limit on correct losses. Only
242 correct calls survived. These samples share readings and editorial
locations. Zero surviving errors here does not guarantee precision on
a new work.

## What a second neighbor buys

Both rules start with the same single-line winners. Each requires
positive evidence, so missing context can cost a correct call. One
shared visible sign pair is enough on a side. To pass both sides,
**one qualifying reading** must match the previous line and the
following line in order. Two different copies cannot each supply half.

| Search outcome | Baseline | Removed by either-side requirement | Removed by both | Extra removals |
| --- | ---: | ---: | ---: | ---: |
| Correct with answer | 905 | 387 | 663 | 276 |
| Wrong with answer | 91 | 86 | 91 | 5 |
| Missing row | 327 | 302 | 327 | 25 |
| Induced subset | 191 | 173 | 191 | 18 |
| Missing work | 121 | 119 | 121 | 2 |

The induced alerts are part of the missing-row count. They relied on
pairs that appeared exclusive only after deletion. Each search answers
a different question. Adding the error counts would count some queries
more than once.

For 85 queries we could both recover a correct answer when present
and elicit an induced alert when absent. The either-side rule kept the
correct call and removed the corresponding alert on **57 of 85**. The
two-sided rule did both on **36 of 85**.

## Missing evidence and visible disagreements

For **482 of the 663 lost correct calls**, at least one qualifying copy
had a missing comparison and no visible mismatch. Even a short text
can match on one side and lack a usable neighbor on the other. Treating
these losses as observed disagreements would overstate the evidence.

| Loss under the two-sided rule | Correct | Wrong | Missing row | Induced subset | Missing work |
| --- | ---: | ---: | ---: | ---: | ---: |
| Both sides comparable on every copy, all copies fail | 100 | 21 | 91 | 57 | 25 |
| Incomplete, each copy has a visible mismatch | 81 | 29 | 100 | 59 | 32 |
| Incomplete, some copy has no visible mismatch | 482 | 41 | 136 | 75 | 64 |

A mismatch means two available lines shared zero pairs. It cannot
disprove a textual parallel. A missing comparison has no score. We
also compared both rules on **exactly the same complete cases**, where
both directions were comparable on every qualifying copy.

| Complete cases only | Calls | Removed by either-side requirement | Removed by both |
| --- | ---: | ---: | ---: |
| Correct with answer | 319 | 26 | 100 |
| Wrong with answer | 21 | 18 | 21 |
| Missing row | 91 | 77 | 91 |
| Induced subset | 57 | 47 | 57 |
| Missing work | 25 | 24 | 25 |

Even here the second requirement discarded another 74 correct calls
to eliminate three more present errors. Of the 242 correct calls
retained overall, 219 were complete cases. Another 23 had a supporting
copy alongside an incomplete alternative.

## Variation across works

Cells show **removed by both / original calls**. Parentheses give
additional removals over the either-side rule. A dash means there
were no opportunities.

| Work | Queries | Correct lost | Wrong removed | Missing row | Induced subset | Missing work |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Creation I | 593 | 210/267 (+87) | 29/29 (+0) | 73/73 (+2) | 39/39 (+2) | 28/28 (+0) |
| Erra I | 174 | 60/81 (+27) | 10/10 (+0) | 35/35 (+0) | 18/18 (+0) | 21/21 (+2) |
| Descent of Ištar | 66 | 25/36 (+15) | 2/2 (+0) | 6/6 (+1) | 3/3 (+1) | 2/2 (+0) |
| Theodicy | 29 | 10/12 (+4) | 2/2 (+0) | 4/4 (+0) | 2/2 (+0) | 2/2 (+0) |
| Righteous Sufferer I | 293 | 112/188 (+44) | 8/8 (+2) | 71/71 (+16) | 54/54 (+13) | 18/18 (+0) |
| Counsels of Wisdom | 149 | 40/42 (+18) | 4/4 (+0) | 7/7 (+0) | 3/3 (+0) | 12/12 (+0) |
| Prayer to Šamaš | 198 | 75/75 (+0) | 14/14 (+0) | 39/39 (+0) | 17/17 (+0) | 14/14 (+0) |
| Prayer to Nabû | 0 | — | — | — | — | — |
| Hymn to Gula | 382 | 131/204 (+81) | 22/22 (+3) | 92/92 (+6) | 55/55 (+2) | 24/24 (+0) |

Šamaš lost every correct call. All 75 had incomplete evidence without
a mismatch on at least one copy. Nabû supplied no eligible queries.
The five extra present errors removed came from just two works,
Righteous Sufferer I and Gula. Pooling weights the larger works more.

## Controls and reproducibility

Swapping previous and following reference lines left 11 correct calls
with two-sided support. Requiring two shared pairs in each direction
instead of one left 144 correct calls in normal order. Neither control
retained a wrong call in any search. Since reversing the neighbors
preserves both directions being available for each copy, the drop from
242 to 11 shows that order matters here.

We used the [BF-15 displays and exclusions](../withdrawal-across-works/inputs.json)
and [XI snapshot](../pair-support/plan.md) under the [eBL terms](../../SOURCES.md).
The [original screen](../withdrawal-across-works/result.md) kept 2,607
of 6,618 records. Of these, 1,884 had a counterpart outside their whole
provenance on 630 distinct rows. We checked museum stems and held related
witnesses together. We ran 5,652 searches including 506 strict XI
readings as the absent-work pool. Gilgameš was never a target.

We fixed the [exclusive winners](../weak-pair-veto/result.md) from
[match.py](../../match.py). An eligible copy is a top reading with
a shared pair absent from every other searchable row. We applied the
[manuscript numbering rules](../neighbor-context/plan.md) and admitted
[one-pair neighbors](../short-neighbors/plan.md) as context only.
Exclusions cover both centers and neighbors. A withdrawn row cannot
supply context. Rejected words and line breaks remain boundaries.
Consecutive numbers do not establish physical adjacency.

We followed the plan. A separate implementation using the same literal
and break screens intersected pair sets directly. All per-work and
pooled counts agreed. Both calculations share the public alignments.
A useful next test would use two-sided confirmation to prioritize
review while keeping incomplete cases available, then measure correct
locations found at a fixed review budget on independently labeled works.
Specialist review remains necessary.

Run from the repository root with CPython 3.9 or newer and curl.
On CPython 3.14.6 all 175 tests, README examples and the earlier study
checks passed. Keep downloads outside Git. Changed hashes require a
separately versioned run.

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
python match.py review-example.json
python match.py review-example.json --no-review
python -m unittest discover -s tests -v
python two_sided_context.py "$folder"
```
