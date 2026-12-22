# A gap can give one wrong row a clear lead

**22 December 2026 · Exploratory · [Plan](plan.md) · [Program](../../gap_ties.py)**

With every copy of the correct *Gilgameš* XI row removed, **4 of 6 tied
queries** gave a unique false suggestion when we hid one more sign.
Each of the four came from a different display row. This meets the
planned criterion of at least one case.

In the first such case, three of 279 reference rows shared two distinct
pairs each with the query. Replacing one sign with `?` reduced the
query's distinct pairs from nine to seven. Two rows fell to one point
each. The third **stayed at two** and became the sole suggestion.
The apparent lead came entirely from damage to the evidence for its rivals.

An [invented test](../../tests/test_gap_ties.py) shows how this happens.
Compare `A B C D E F G` with `B C D`, `D E F` and `A B ? F G`.
Hiding `D` costs each of the first two a pair. Both pairs in the third
survive. No pair crosses the new gap. This example illustrates the logic
only. The counts below use the screened edition readings.

## How often did a tie break?

[BF-12](../row-exclusive-pairs/result.md) supplied the unmasked comparison.
All 106 query readings on 42 rows had a visible sign between two visible
neighbours. We tried each such position separately, always starting from
the original query. We kept all 407 masks per search, including 62 leaving
fewer than two distinct pairs. A query counts once in the first table if
**any** mask changes its tie to a wrong suggestion.

| Reference pool | Initially correct / wrong / tied / below two | Affected readings / tied readings | Affected query rows / tied query rows |
| --- | ---: | ---: | ---: |
| XI without the answer row | 0 / 18 / 6 / 82 | 4 / 6 | 4 / 6 |
| XI with the answer | 57 / 7 / 8 / 34 | 4 / 8 | 4 / 8 |
| Ištar only, whole work absent | 0 / 16 / 8 / 82 | 3 / 8 | 3 / 7 |

The next table counts **positions**. Each row shows where masks of the
specified starting outcome ended up. Longer readings contribute more trials.

| Pool | Original outcome | Masks | Correct | Wrong | Tie | Below two |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Missing row | Tie | 35 | 0 | 8 | 20 | 7 |
| Missing row | Wrong | 107 | 0 | 76 | 6 | 25 |
| Answer present | Tie | 49 | 6 | 7 | 31 | 5 |
| Answer present | Correct | 245 | 168 | 0 | 10 | 67 |
| Answer present | Wrong | 33 | 2 | 23 | 3 | 5 |
| Missing work | Tie | 61 | 0 | 9 | 39 | 13 |
| Missing work | Wrong | 90 | 0 | 52 | 4 | 34 |

All initially subthreshold trials stayed below two (265, 80 and 256
respectively). With the row missing, eight masks created an alert and
31 removed one. One of the 76 continuing alerts changed location. With
the work missing, nine created an alert and 38 removed one. When the
answer was available, six masks resolved a tie **correctly**. Rejecting
every suggestion on damaged input would also discard useful leads.

In the first tie that became a wrong suggestion with the answer present,
two of 280 rows led at two. The query lost two of seven pairs. The winner
kept two points, its former rival fell to zero and another row scored one.
With only Ištar, five of 137 rows tied at two. The query went from nine
pairs to seven and the leaders finished at 2, 1, 1, 0 and 0. Across all
three pools, no row gained points. As an additional diagnostic, the new
wrong winner kept the original top score in 8/8, 6/7 and 9/9 tie breaks
respectively (missing row, present, missing work).

**One mask per reading.** Taking only the lower middle eligible position
in each query created two missing-row alerts and removed eight, leaving
12 of 106. With Ištar alone, one appeared and seven disappeared, leaving
10. With the answer present, one tie became correct and none became
wrong. Correct suggestions fell from 57 to 31 and wrong ones from 7 to 4.
The exhaustive search establishes possibility. It overweights queries
with many places to hide a sign.

## What was held fixed

We used the [BF-09 files and SHA-256 values](../pair-support/plan.md)
from verified local copies on 22 December 2026. See the
[eBL credits and CC BY-NC-SA 4.0 terms](../../SOURCES.md#bf-09--two-works-three-displays)
for this local noncommercial check. Manual checks covered join notes,
lettered pieces, plain multi-sign words, supplied and flagged readings,
dividers and breaks. All 18 Library witnesses had distinct museum stems
and distinct screened sequences. Unknown joins remain possible.

- **XI** had 1,122 readings. We excluded three quotations, three omissions
  and 603 readings with fewer than two distinct pairs, including six empty
  ones. Seven of 14 spanning readings had already failed the minimum.
  Removing the other seven left 506. We withheld the query's entire
  provenance. The 400 readings without a counterpart on the same row
  outside their provenance remained eligible as references for other groups.
- **Ištar** had 296 Library readings. One omission and 76 short readings
  left 219 on 137 rows. As in BF-09, explicit breaks within a record
  stayed as boundaries. We never concatenated readings.

Only literal manuscript signs entered [match.rank](../../match.py).
Rejected items, including restorations and uncertain words, each left
a boundary. The scorer received lines and opaque integer IDs. Titles,
catalogue fields, editorial master lines and answer labels supplied no
evidence. Each row took its best single reading's score. As in BF-12,
we required a unique top row at two or more pairs. Cross-row ties abstain
even though the CLI lists tied candidates. We used a minimum of one only
to describe losing scores after a decision. The matcher is unchanged.

The [plan](plan.md) preceded the mask calculations. No selection or scoring
rule changed. Codex implemented the check. A second AI calculation using
direct pair intersections and the same literal parser reproduced the main
counts on these inputs. No fresh sample or specialist review was involved.
Six tied readings give little precision, and masks share rows and witnesses.
This measures location against one edition under artificial damage. A
different row can preserve a genuine parallel. Attribution, restoration and
physical joins require specialist evidence. A next test could use one gap
per reading drawn from observed damage lengths on curator-held works.

## Reproduce

Run from the repository root with Python and its standard library. On
Windows with CPython 3.11.1, the examples gave two hits tied at two and
then an empty list. All 99 tests passed. For the study, point `$folder`
to the two pinned files outside Git or fetch them as below. A changed
live display, conflicting museum stems or a baseline mismatch stops the run.

```powershell
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v

$folder = New-Item -ItemType Directory -Path (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid()))
$base = "https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw"
curl.exe -fL --compressed "$base/Standard_Babylonian_XI.json" -o "$folder/XI.json"
curl.exe -fL --compressed "https://www.ebl.lmu.de/api/texts/L/1/8/chapters/Standard%20Babylonian/-/display" -o "$folder/ishtar.json"
python -X utf8 gap_ties.py "$folder"
```
