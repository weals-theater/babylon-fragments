# BF-07 · A larger lead filters both mistakes and good suggestions

**2026-12-22 · Exploratory · [Frozen plan](plan.md)**

Requiring a lead of two shared pairs over the next row removed **nine wrong locations and six correct ones**. When the target was absent, 24 of 86 queries still triggered a unique false alert. A larger lead alone cannot establish a location.

The original question about consecutive physical lines remains open. Of 250 Library records, 235 carry only a Roman column label and 15 have no label. This snapshot lacks explicit face labels. We did not reconstruct physical order from editorial positions or test reversal.

## One fixed pool, two decisions

[BF-06](../gilgamesh-lines/result.md) retained 146 of 250 Library readings with enough literal pairs. Of those, 86 had an eligible counterpart in another family. They span 42 display rows and six families. The program reproduced the baseline counts before scoring the new margin. It compares the best readings at two distinct locations, including rivals below the absolute cutoff. A missing runner-up scores zero.

Every column below counts queries out of the same **86**. The first three outcomes partition the target-present trials. The last two columns are separate controls. Removing the target also removes it as a possible runner-up.

| Required lead, minimum two pairs | Correct | Wrong | Abstained | False alert after hiding target row | Alert in nine other works |
| --- | ---: | ---: | ---: | ---: | ---: |
| One pair | 17 | 17 | 52 | 37 | 11 |
| Two pairs | 11 | 8 | 67 | 24 | 1 |

Both predictions held in aggregate. One family lost a correct suggestion without removing any wrong one. The two largest families each lost as many correct as incorrect suggestions. The apparent benefit depends on which manuscripts are represented.

| Queries per anonymous family | Correct lost | Wrong removed |
| ---: | ---: | ---: |
| 4 | 0 | 1 |
| 7 | 1 | 0 |
| 8 | 0 | 2 |
| 9 | 0 | 1 |
| 24 | 2 | 2 |
| 34 | 3 | 3 |

The other-work index combines 2,430 overlapping eligible line entries at 1,157 distinct work–row positions from 720 preprocessed passages. This control counts unique suggestions. BF-06 counted any hit there, including ties. The two measurements answer different questions.

For context, BF-06's previously reported three-pair minimum gave 11 correct, 12 wrong and 18 absent-row alerts. The two-point lead produced the same correct count with four fewer wrong suggestions when the target was present and six more alerts when absent. Equal totals need not reflect identical cases.

## Limits and reproduction

An AI assistant reused the same data, parser, group split and known baseline outcomes. The scoring function receives only literal pairs. The analyst could see the public edition. This is a follow-up within one work, with repeated rows and shared histories. A second calculation sorted individual readings and checked every competing position directly. It reproduced both sets of totals on the same parsed inputs. There has been no external replication or specialist review. A fresh curator-held multi-work test should vary how often a correct location is missing before choosing a cutoff.

CPython 3.12.16. No changes to the [planned comparison](plan.md). Follow the [BF-06 retrieval commands](../gilgamesh-lines/result.md#limits-and-replication) from the repository root. In the same shell, run the command below. Both input hashes are checked. Only aggregates are printed.

```sh
python gilgamesh_margin.py "$folder/XII.json" "$folder/controls.json"
```
