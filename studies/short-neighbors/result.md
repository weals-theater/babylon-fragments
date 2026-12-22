# BF-20 · A short neighboring line also matched the wrong location

**22 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../short_neighbors.py)**

Allowing one-pair lines as context rejected **neither of the two
Gilgameš XII alerts** and lost **none of five correct calls**. The first
alert gained support. The second remained untestable. Requiring positive
support would remove only the second alert and lose three correct calls.
The prediction failed. We kept the matcher unchanged.

## The two cases

[BF-19](../neighbor-context/result.md) required at least two visible pair
types on a line to use it as context. Here we hold agreement fixed at
one shared pair in either direction. We change only which neighboring
lines are available. The counts below are shared pair types in a single
direction. A dash means no comparison was possible.

| Central match | Candidate | Previous | Following | Decision |
| --- | --- | ---: | ---: | --- |
| Three signs | Wrong winner | 1 | 0 | Supported |
| Three signs | Restored answer | 1 | 1 | Supported |
| Four signs | Wrong winner | — | — | Unknown |
| Four signs | Restored answer | — | — | Unknown |

With three signs, the following line distinguished the two locations,
but the previous line agreed with both. Support in either direction
was sufficient. With four signs, neither reference had any visible
neighbor pairs to compare. Both wrong winners had the same contextual
evidence before and after restoration. Neither tie resolved under the
planned rule. Favoring agreement on both sides would be a different
test and the first case is now exposed.

## What changed on XII

The first two numeric columns count **rejections** before and after
admitting short neighbors. The last three describe the expanded search.
Requiring positive support removes both rejected and unknown calls.

| Outcome | Earlier rejections | New rejections | Supported | Unknown | Lost if support required |
| --- | ---: | ---: | ---: | ---: | ---: |
| Correct with answer | 0/5 | 0/5 | 2 | 3 | 3/5 |
| Wrong with answer | 3/7 | 4/7 | 2 | 1 | 5/7 |
| Missing row | 3/9 | 4/9 | 3 | 2 | 6/9 |
| Affected subset | 0/2 | 0/2 | 1 | 1 | 1/2 |
| Missing work | 1/1 | 1/1 | 0 | 0 | 1/1 |

One untestable correct call gained support and one untestable wrong
call was rejected. With the answer removed, one untestable alert gained
support and another was rejected. Only the former belonged to the two
affected alerts. All other decisions stayed the same. The results concern
different searches on the same queries. They cannot be added together
to estimate net savings. The five correct calls give little precision.

## Reproduction and limits

We used the [pinned XII and Ištar inputs](../pair-support/plan.md)
and [existing eBL credits and terms](../../SOURCES.md). Keep the
[BF-19 exclusions](../neighbor-context/result.md), manuscript numbering,
provenance split and literal boundaries. Of 252 XII records, 137 were
eligible centers. We kept the same 37 queries on 18 rows and 219 Ištar
controls. Of 22 additional one-pair XII readings without omissions or
spanning text, 16 were immediate neighbors of at least one eligible
center before withdrawal. For Ištar these counts were 15 and nine.
A withdrawn row cannot supply short neighbors. Spanning control
readings still enter the central search alone.

The two arms share all 111 central rankings. The loader retains its
two-pair default. We followed the plan. A separate enumeration using
the same literal and break screens reproduced every transition and
both cases. These repeated comparisons use public editorial alignments.
Independent labels and specialist review remain outstanding. A future
test could compare one-sided and two-sided agreement on fresh works.

From the repository root use CPython 3.9 or newer and curl. All 168
tests, the README examples and the earlier study checks passed on
CPython 3.14.6. Keep inputs outside Git. The program checks both hashes.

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
python short_neighbors.py "$folder"
```
