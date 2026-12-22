# Three recurring pairs can point to one wrong row

**22 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../row_exclusive_pairs.py)**

With every copy of the answer row removed, one *Gilgameš* XI reading
matched three distinct pairs on a single row. The next best row scored
two. Among 279 candidate rows, the three pairs occurred on **2, 4 and
16 rows** respectively, counting the winner. Only their combination
picked out this location. The longest shared run was three signs.

This was the first alert rejected by the planned rule in input order.
The rule keeps a winner only if a top reading shares at least one pair
that occurs on no other eligible reference row. The first alert
that **passed** shows the limit. A five-sign run gave the wrong row
four points against one for the next row. Its pairs occurred on 1, 1,
1 and 2 of 279 rows. Even three exclusive pairs failed to locate the
line when the answer was missing.

## Same 106 queries in each search

The rule removed **6/18** missing-row alerts and lost **3/57** correct
locations. The planned comparison holds here (1/3 > 1/19). With the
correct row available, the cost was three correct suggestions for two
errors removed. With the whole work absent, 14 of 16 alerts survived.

| Index | Below two | Tied rows | Correct, baseline → kept | Wrong, baseline → kept |
| --- | ---: | ---: | ---: | ---: |
| XI with the answer | 34 | 8 | 57 → 54 | 7 → 5 |
| XI without the answer row | 82 | 6 | — | 18 → 12 |
| Ištar only | 82 | 8 | — | 16 → 14 |

At a baseline score of exactly two, correct locations fell from 23 to 21,
wrong locations from 2 to 1, missing-row alerts from 8 to 5 and missing-work
alerts from 11 to 10. Thus three missing-row alerts were rejected even
above the minimum. Ties and below-threshold cases always abstained.

| Query provenance | Queries | Correct | Wrong with answer | Missing row | Missing work |
| --- | ---: | ---: | ---: | ---: | ---: |
| Nineveh | 60 | 33 → 33 | 2 → 2 | 5 → 5 | 7 → 6 |
| Babylon | 30 | 17 → 15 | 5 → 3 | 11 → 5 | 7 → 6 |
| Aššur | 12 | 6 → 5 | 0 → 0 | 2 → 2 | 2 → 2 |
| Kalḫu | 4 | 1 → 1 | 0 → 0 | 0 → 0 | 0 → 0 |

**All six missing-row rejections came from Babylon**, represented by
one Library witness. The other 76 queries lost one correct location
without removing a single missing-row alert. The 106 readings share
42 display rows, witnesses and one edition. One alert changes the
primary removal rate by 1/18. These dependent observations give little
support for adopting the rule across works.

## What the comparison measures

The [unchanged baseline](../../match.py) scores each reading separately
using temporary integer IDs. A suggestion requires two or more distinct
visible pairs and a unique top row. We count each pair once per row
after all exclusions, including in readings below the match cutoff. A
lower scoring reading cannot rescue a winner. Rejection never promotes
another row. Run length and runner-up scores only describe the two cases.

In an [invented example](../../tests/test_row_exclusive_pairs.py), the query
`A B ? C D` matches a row with the same two pairs. Rows `A B X` and
`Y C D` each score just one, so neither appears in the default results.
Both matter when counting how often the winning pairs occur. The gap
prevents `B C` from counting. This example tests the code only.

The [plan](plan.md) was committed before checking these frequencies.
Earlier totals and public editorial locations were known. This tests
line location at a fixed cutoff, without the protocol's work-level
review budget or blind labels. Exclusivity depends on what remains in
the index. A repeated pair need not be a formula, and a wrong location
may preserve a real parallel. Only a specialist can assess that. No
attribution, restoration or physical join is proposed. A useful next
test would repeat the fixed rule on curator-held works with multiple
witnesses per provenance.

## Inputs and checks

We reused the [BF-09 files and SHA-256 values](../pair-support/plan.md)
on 22 December 2026. See the [eBL editors and CC BY-NC-SA 4.0 terms](../../SOURCES.md#bf-09--two-works-three-displays).
The XI file came from a verified local copy and the Ištar display from
eBL. Local noncommercial scoring used only Library manuscript content.
Codex inspected join notes, museum stems and sample gaps. The 18
Library witnesses had distinct museum stems and distinct full sequences
after screening. The XI split withheld the query's whole provenance,
keeping related pieces together. Ištar supplied only references.

- **XI** had 1,122 readings. We excluded three quotations and three
  records with omissions. Of 1,116 left, 603 lacked two distinct pairs,
  including six empty readings. Seven of the 14 readings crossing a line
  or column break already failed that minimum. Removing the other seven
  left 506. Of those, 400 lacked an eligible counterpart outside their
  provenance. All eligible outside readings remained candidate material.
- **Ištar** had 296 Library readings. One had omissions and 76 more lacked
  two pairs. The BF-09 control retained 219 readings on 137 rows, keeping
  explicit breaks within records. Both screens replaced rejected items,
  including supplied or uncertain words, with `?`. No records were joined.
  Titles, catalogue metadata and reconstructed master lines never entered
  the matcher.

Codex implemented the study. A separate AI calculation intersected pair
sets directly and removed pairs seen on other rows. It reproduced the
counts on the same parsed inputs. No scoring rule changed after inspection.
Fresh-corpus replication and specialist review remain open.

## Reproduce

Run from the repository root. The [BF-10 shell commands](../xi-split/result.md#reproduce)
also fetch the two files. Keep them outside Git. The program stops on
hash drift or a baseline mismatch. A changed live display needs a new check.
With CPython 3.11.1 on Windows, the examples returned two tied hits and
then an empty list. All 49 tests passed.

```powershell
$folder = New-Item -ItemType Directory -Path (Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid()))
$base = "https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw"
curl.exe -fL "$base/Standard_Babylonian_XI.json" -o "$folder/XI.json"
curl.exe -fL "https://www.ebl.lmu.de/api/texts/L/1/8/chapters/Standard%20Babylonian/-/display" -o "$folder/ishtar.json"
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python -X utf8 row_exclusive_pairs.py "$folder"
```
