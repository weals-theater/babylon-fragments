# BF-09 · Two disjoint pairs can still come from one phrase

**22 December 2026 · Exploratory · [Plan](plan.md) · [Program](../../pair_support.py)**

On *Gilgameš* XI, requiring two pairs with no shared sign position
removed **27 wrong locations and 37 correct ones**. It removed a larger
fraction of errors (27/49, 55.1%) than of correct answers (37/175, 21.1%).
When the correct row was missing, unique false alerts fell from 107 to 48.
Both predictions held on XI. The preferential rejection of errors did
not carry over to either other sample.

**What explains the difference?** At a score of exactly two, the filter
discarded 27/29 wrong answers (93.1%) and 37/40 correct ones (92.5%) on XI.
Errors were much more likely to start at that score. Across all three
samples and all conditions, every unique winner scoring at least three
passed. Here, raising the minimum to three produced much the same trade-off.
The evidence gives little reason to adopt the new filter as a default.

## Relationship to PR #8

We committed the plan locally before scoring. It retains its original
BF-08 label. When preparing publication we found a separate
[PR #8](https://github.com/weals-theater/babylon-fragments/pull/8) that had
used that number and the same filenames. We assigned this study BF-09
and moved the files. The study design, analysis and counts are unchanged.
For integration into main, three links in the [original plan](https://github.com/weals-theater/babylon-fragments/blob/5559c77d0c9833fa034f41d9165c2191cc057c00/studies/pair-support/plan.md)
now point to the earlier studies at their pinned revision. The reader
lives in `tablet_readings.py` so BF-09 can run without the other branches.

Both studies use the same XI snapshot. PR #8 withheld a whole provenance
and excluded readings spanning breaks or columns. Here we withheld one
family at a time and preserved boundaries within a display row. PR #8
reports 106 queries and compares absolute losses. Our 385-query test
compares fractions. Even here the absolute cost was 37 correct answers
for 27 errors removed. The two samples overlap and provide no independent
replication on XI. The other composition and whole-work controls are
additional checks.

## What counts as a match

For each query we withheld its entire manuscript family. We ran
[match.rank](../../match.py) on single readings, using temporary integers
for candidate IDs. The highest score at a location comes from one reading.
A tie between locations gives no suggestion. The filter can only withdraw
a suggestion. It checks all occurrences of the same two distinct pair
types in the query and in one top-scoring reading at the winning row.
Neither text may reuse a position for those two pairs.

In the invented example `Q A B C D` versus `X A B C D`, one short expression
supplies three pairs. Even the disjoint pairs `A B` and `C D` agree.
In XI, **38 of 48** surviving alerts with the target row removed shared
a continuous four-sign run with distinct outer pairs. This also happened
in **6 of 11** surviving alerts when searching only *Descent of Ištar*.
The diagnostic counts a query once if any best reading has such a run.
It does not establish how the repetition arose. A different location can
preserve a real parallel. These are location errors against an edition.

## Paired comparisons

Each row uses the same queries across rules. Triples give **correct /
wrong / abstained** when the target is available. The first two columns
of counts include the same minimum of two. The last uses three with no
positional filter.

| Sample | Queries | Baseline | Disjoint pairs | Minimum three |
| --- | ---: | ---: | ---: | ---: |
| Gilgameš XI | 385 | 175 / 49 / 161 | 138 / 22 / 225 | 135 / 20 / 230 |
| Descent of Ištar | 156 | 83 / 12 / 61 | 62 / 9 / 85 | 58 / 9 / 89 |
| Gilgameš XII | 86 | 17 / 17 / 52 | 11 / 12 / 63 | 11 / 12 / 63 |

On Ištar the filter removed 3/12 errors and 21/83 correct answers. On XII
it removed 5/17 and 6/17. Among winners scoring exactly two, the filter
kept 4/25 correct and 0/3 wrong on Ištar, and 0/6 and 0/5 on XII.
On XI it kept 3/40 and 2/29. The small denominators limit comparisons.

For each missing-row trial we removed **every** reading of the target row
from the cross-family pool. The separate missing-work trials replaced the
pool with a different composition. Any hit includes ties at two or more
pairs. The last three columns count unique false suggestions. All remaining
queries received no suggestion under the respective rule.

| Query sample | Search condition | Any hit | Baseline | Disjoint pairs | Minimum three |
| --- | --- | ---: | ---: | ---: | ---: |
| XI | Row missing | 153 | 107 | 48 | 44 |
| XI | Ištar only | 60 | 36 | 11 | 6 |
| Ištar | Row missing | 57 | 37 | 26 | 24 |
| Ištar | XI only | 51 | 15 | 9 | 5 |
| XII | Row missing | 44 | 37 | 19 | 18 |
| XII | Ištar only | 9 | 4 | 4 | 1 |

All four cross-work errors for XII survived. Pool sizes and texts differ
across conditions. The missing-work counts apply to one alternative work
per sample. They are separate from BF-06's nine-work comparison.

## Evidence and exclusions

We used the [pinned displays](plan.md) and the BF-06 parser. Manual spot
checks covered supplied, damaged and uncertain words, marks, indices and
simple separators before scoring. Rejected words and nonwords leave a
boundary. A rejected word can contain sound signs. No pairs cross a boundary.
Only literal, case-sensitive readings reach the scorer. Spellings can differ
for the same sign. Reconstructed lines, catalogue fields, translations and
editorial annotations contribute no tokens.

| Count | XI | Ištar | XII |
| --- | ---: | ---: | ---: |
| Display rows | 329 | 148 | 139 |
| Library witnesses / families | 14 / 8 | 4 / 3 | 9 / 7 |
| Quotation readings excluded | 3 | 0 | 2 |
| Library readings before exclusions | 1,119 | 296 | 250 |
| Excluded for omitted words | 3 | 1 | 0 |
| Words retained / rejected in remaining readings | 1,595 / 6,856 | 837 / 1,231 | 397 / 1,588 |
| Nonword boundaries | 422 | 87 | 36 |
| Fewer than two distinct pairs | 603 | 76 | 104 |
| Eligible readings / rows | 513 / 293 | 219 / 137 | 146 / 102 |
| Without eligible counterpart outside family | 128 | 63 | 60 |
| Queries / rows / families | 385 / 165 / 8 | 156 / 74 / 3 | 86 / 42 / 6 |

All 27 Library witnesses have different museum number stems. We reviewed
sigla, manuscript notes and join references for conflicts. Quoted XI
witnesses in XII were excluded. Grouping by provenance, period and numeric
siglum stem kept lettered pieces together. This check cannot rule out
unrecorded joins. The two Gilgameš tablets were searched separately.

The table shows how losses vary within XI. A dash means there were
no original errors to remove. In two small families the
filter lost all correct suggestions and removed no errors. The program
also prints anonymous family counts for Ištar and XII.

| XI queries per family | Correct lost / original | Wrong removed / original |
| ---: | ---: | ---: |
| 5 | 1 / 1 | — |
| 5 | 2 / 2 | — |
| 7 | 0 / 4 | — |
| 30 | 5 / 17 | 1 / 5 |
| 49 | 8 / 19 | 4 / 7 |
| 73 | 5 / 33 | 6 / 8 |
| 97 | 7 / 47 | 9 / 15 |
| 119 | 9 / 52 | 7 / 14 |

Counts share rows and manuscript histories. There are only two works.
A confidence interval treating queries as independent would be misleading.
The prior XII results were known and the analyst could see the editions.
We followed the planned scoring and stopping rules. For the structural check
we counted shared four-sign runs across all winners. A future test should
compare the two rules within score strata on fresh, curator-held works
and specify the cost of losing a correct location.

## Reproduce

From the repository root, use Python with the standard library. The run
used CPython 3.14.6. If the interpreter is named `python3`, use that name
in the commands below. Keep the inputs outside the checkout. The live
Ištar display can change. The program stops on any checksum mismatch or
a failure to reproduce the XII baseline. Preserve the original input
if the edition changes and version any new analysis separately.

```sh
folder=$(mktemp -d)
base=https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw
curl -fsSL --compressed "$base/Standard_Babylonian_XI.json" -o "$folder/XI.json"
curl -fsSL --compressed "$base/Standard_Babylonian_XII.json" -o "$folder/XII.json"
curl -fsSL --compressed 'https://www.ebl.lmu.de/api/texts/L/1/8/chapters/Standard%20Babylonian/-/display' -o "$folder/ishtar.json"
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python pair_support.py "$folder"
```

Both examples and 43 tests passed on the original branch based on BF-07.
The standalone integration with BF-08 reproduced the complete output.
Codex prepared the plan, inspected the
parser, implemented the comparison and ran the checks. A second AI agent
used a manual family map and enumerated disjoint pair combinations on the
same inputs. Direct intersections agreed with the baseline scores. The
agent reproduced the paired counts, including score-two retention and
family totals. Both runs used the same word parser. There has been no
external replication or specialist review. No attribution or physical
join is proposed.
