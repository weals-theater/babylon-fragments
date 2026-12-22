# BF-06 · A unique match can be the wrong line

**2026-12-22 · Exploratory · [Frozen plan](plan.md)**

The pair baseline made 34 unique suggestions in 86 attempts. Exactly half located the indexed row. When all copies of the target row were hidden, **37 of 86 queries still produced a unique suggestion**. Uniqueness alone gives little assurance that the position is right.

## What entered the test

The [fixed edition](../../SOURCES.md#bf-06--gilgameš-xii) has 139 display rows. We excluded two quotation records and retained 250 readings from nine Library witnesses. Grouping related sigla gave seven families. These are conservative editorial groups. Physical joins were not tested.

A pre-scoring inspection of sample tokens checked that indices survived, while damaged, enclosed, removed and uncertain words became boundaries. The strict parser retained 397 of 1,985 words. The other 1,588 words and 36 nonwords were boundaries. This discards some sound signs along with their damaged neighbors. Scores compare literal transliteration pairs. Distinct spellings can represent the same sign.

Of 250 readings, 104 lacked two distinct pairs. The remaining 146 covered 102 display rows. Another 60 lacked an eligible counterpart outside their family. **86 queries from six families covering 42 rows** remained. Each query searched all eligible readings from other families. Only sets of pairs reached the scorer. The evaluator used edition positions to group scores and assess outcomes. The source labels were public and available to the analyst. No outside curator blinded this test.

## Paired outcomes

Each row of the table uses the same 86 queries. Only a single highest-scoring location above or at the minimum triggers a suggestion.

| Minimum shared pairs | Target available | Unique correct | Unique wrong | Tied best | Below cutoff | Any hit |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| 2 | Yes | 17 | 17 | 23 | 29 | 57 |
| 2 | No | 0 | 37 | 7 | 42 | 44 |
| 3 | Yes | 11 | 12 | 6 | 57 | 29 |
| 3 | No | 0 | 18 | 2 | 66 | 20 |

At two pairs, 22 of 23 ties included the correct row. Removing a correct answer can make an ambiguous alternative look decisive. Of the 17 initially correct suggestions, 13 became abstentions and four became false alerts. That narrow prediction held, but the full missing-row test produced more false alerts than the original test produced correct locations. At three pairs, all six ties included the target and nine of 11 correct suggestions became abstentions. A wrong location might still carry a textual parallel.

The separate missing-composition test retained all 720 control passages from nine other works after checking museum IDs and group labels. Their 2,520 line entries yielded 2,430 eligible entries. Passages overlap, giving 1,366 distinct eligible pair sets. Deduplication leaves the any-hit statistic unchanged. Prior cleaning prevents us from independently ruling out all supplied readings in these controls. **22/86** queries found at least one two-pair hit. The secondary index uses previously cleaned readings, a different size and an any-hit rule. Its counts cannot be compared directly to unique locations.

## Limits and replication

At two pairs, correct counts by anonymous family were 0/4, 0/8, 0/9, 1/7, 6/24 and 10/34. Two groups account for 16 of 17 successes. Queries share rows, family histories and one work. Treating them as 86 independent trials would understate uncertainty. This tests an edition's alignment, without establishing new readings or the BF-01 effect of line order. Next, repeat on independently curated works and check whether context resolves ties without increasing absent-work alerts.

An AI assistant prepared the plan, checked tokens and ran the analysis using CPython 3.12.16. No scoring change from the plan. A separate implementation used the edition’s numbered labels and an explicit family map. It reproduced the primary counts and the missing-answer tests on the same inputs. Of the 37 false alerts, 17 were wrong to begin with, 16 had been ties and four had been correct. There has been no external replication or specialist review.

From the repository root, save both external files outside the checkout. The program verifies the [planned hashes](plan.md) and prints aggregates only.

```sh
base=https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data
folder=$(mktemp -d)
curl -fL "$base/raw/Standard_Babylonian_XII.json" -o "$folder/XII.json"
curl -fL "$base/gaps/controls.json" -o "$folder/controls.json"
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python gilgamesh_lines.py "$folder/XII.json" "$folder/controls.json"
```
