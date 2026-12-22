# BF-10 · The manuscript split explains most of the 385-to-106 gap

**22 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../xi_split.py)**

With the same line exclusions, withholding a whole provenance instead
of a manuscript family reduced *Gilgameš* XI from **375 queries to 106**.
All 269 lost queries still passed the sign screen. They had no eligible
copy of their row left outside the larger group. On the same 106 queries
the split changed 20 baseline decisions. The line screen alone changed
at most one. Both planned comparisons held.

A smaller pool can still introduce errors. Under either line screen,
switching to provenance turned two ties into unique wrong suggestions.
When all copies of the target row were removed, three queries newly
triggered false alerts, even as the total number of alerts fell.

## How the two studies fit together

[PR #8](https://github.com/weals-theater/babylon-fragments/pull/8) excluded
all manuscripts of the same provenance and dropped readings spanning lines
or columns. [PR #9](https://github.com/weals-theater/babylon-fragments/pull/9)
excluded a family at a time and kept such readings with explicit boundaries.
We crossed both choices on the [same edition](../pair-support/plan.md).
A family combines provenance, period and numeric siglum stem. A query must
have an eligible reading of the same row outside its group.

Counts below give **correct / wrong** unique locations. The last column
gives false alerts before and after the disjoint-pair filter when the
correct row is absent. A tie or a score below two produces no suggestion.

| Exclude | Spanning readings | Eligible | Queries / rows | Baseline | Filtered | Row absent |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Family | Keep (#9) | 513 | 385 / 165 | 175 / 49 | 138 / 22 | 107 → 48 |
| Family | Drop | 506 | 375 / 161 | 174 / 49 | 136 / 22 | 102 → 48 |
| Provenance | Keep | 513 | 107 / 42 | 57 / 7 | 38 / 5 | 18 → 10 |
| Provenance | Drop (#8) | 506 | 106 / 42 | 57 / 7 | 38 / 5 | 18 → 10 |

Switching the split removed 278 queries with boundaries retained and
269 with the stricter screen. Tightening the screen first removed ten
family queries. Seven were screened directly and three lost their last
counterpart. With provenance already withheld, the screen removed just
one query directly. The choice of order affects how the losses add up.

## Same queries, different candidates

The intersection contains 106 readings on 42 display rows. We identified
each by its original row, variant and record indices before filtering.
Each condition kept its full eligible reference pool, including references
that could never serve as queries. Only screened tokens reached the scorer.
Changing the winning row counts as a change even if both locations are
wrong. Ties and below-cutoff outcomes are separate decisions.

| Exclude | Spanning readings | Correct / wrong | Tied / below | Filtered correct / wrong | Row absent |
| --- | --- | ---: | ---: | ---: | ---: |
| Family | Keep | 59 / 10 | 15 / 22 | 41 / 6 | 26 → 14 |
| Family | Drop | 60 / 10 | 14 / 22 | 41 / 6 | 24 → 14 |
| Provenance | Keep | 57 / 7 | 8 / 34 | 38 / 5 | 18 → 10 |
| Provenance | Drop | 57 / 7 | 8 / 34 | 38 / 5 | 18 → 10 |

With boundaries retained, withholding the whole provenance gained five
correct locations and lost seven. With spanning readings dropped it gained
five and lost eight. Both comparisons changed 20 decisions. Changing only
the screen changed one decision under family withholding and none under
provenance withholding.

Comparing the two published settings directly, all 20 changes came from
the 60 common Nineveh queries. The other 46 queries came from Babylon (30),
Aššur (12) and Kalḫu (4). The two endpoints also differed on 21 decisions
after target removal. Eleven alerts disappeared and three appeared.
The program reports this combined comparison by provenance separately
from the four single-factor contrasts.

Using only 219 eligible readings from *Descent of Ištar* as the reference
pool gave identical decisions across conditions. Of 106 queries, 16 gave
a unique false suggestion and six survived the filter. This checks that
the pipeline keeps the same queries and scoring when the pool is fixed.

## Audit and uncertainty

From 1,122 readings we excluded three quotations and three readings with
omissions. Of the remaining 1,116, 603 lacked two distinct visible pairs,
including six empty readings. Fourteen readings spanned a line or column
boundary. Seven already failed the pair minimum. The stricter screen
removed the other seven from 513 eligible readings. Neither method forms
a pair across a break, a damaged word or a supplied reading.

We checked the 14 Library witnesses, eight families and four provenances
against the prior grouping and join notes. Museum stems were distinct and
no two full witness token sequences matched. We checked the two word
parsers on the XI input before the comparison. Surviving tokens and
boundaries agreed. A separate checkout of the six files changed in
[PR #8 at 260f7c9](https://github.com/storozhukkk/babylon-fragments/commit/260f7c9d8a60879492151cd2b49cc0ffb2adac18)
on its base passed 13 tests and reproduced its published results.

Codex implemented the [prespecified comparison](plan.md). A second AI
calculation used a manual family map, direct pair intersections and
independent enumeration of disjoint positions with the same BF-06 word
parser. It reproduced the counts. We also tabulated newly introduced
errors to explain the paired changes. No rule changed after scoring.

Both endpoints were known. Queries share witnesses and rows in one
edition, and the changes concentrate in a single provenance. These counts
cannot distinguish a geographic effect from a change in the number or
quality of available witnesses. A fresh test should compare equal-sized
pools on curator-held works. No textual attribution or join is proposed.

## Reproduce

CPython 3.14.6, standard library. Both examples and 53 tests passed on
the original branch based on BF-07 through BF-09. With only BF-08 through
BF-10 integrated, all 35 tests passed and all three reports reproduced.
Run from the repository root with the [BF-09 inputs and
credits](../../SOURCES.md#bf-09--two-works-three-displays). Only the two
files below are needed. The program checks both hashes, both published
endpoints and the invariant Ištar control. A revised live edition will
need a separate analysis.

```sh
folder=$(mktemp -d)
base=https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw
curl -fsSL --compressed "$base/Standard_Babylonian_XI.json" -o "$folder/XI.json"
curl -fsSL --compressed 'https://www.ebl.lmu.de/api/texts/L/1/8/chapters/Standard%20Babylonian/-/display' -o "$folder/ishtar.json"
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python xi_split.py "$folder"
```
