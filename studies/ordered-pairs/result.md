# BF-01 · Line order lost 12 assignments in a synthetic test

**2026-12-21 · [Prior plan](plan.md) · [Protocol](../../docs/protocol.md)**

The prediction failed. With up to 20 reviews per work, ordered rarity recovered **140 of 240** generated assignments. Counting distinct pairs recovered **152**. Both gave at least one suggestion to the same eight absent queries. The order rule left 12 review slots empty across four works. It tied the baseline on the other four and won on none.

This measures behavior on deliberately constructed examples. No tablets, transliterations, real assignments or independently verified line parallels were evaluated.

## Calibration and evaluation

Each split contains eight indexed works and eight absent works, with 30 queries per work. There are 240 recoverable and 240 absent queries per split. Every query was scored against every indexed work. No case was excluded. The absent rate counts queries with at least one suggestion **before** the review cap. Correct and reviewed counts are **after** the cap.

For each method the cutoff was the smallest positive development score yielding at most 24 of 240 absent queries with suggestions. A tie at that score was included in full. Development cutoffs were fixed before evaluation. Discrete scores made the achieved rates lower than the common 10% ceiling.

| Method | Cutoff | Development absent / 240 | Evaluation absent / 240 | Correct / reviewed | Mean correct per work | Mean change from count |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Count | 3 | 8 | 8 | 152 / 160 | 19 | 0 |
| Rarity | 4.512232190329 | 8 | 8 | 145 / 153 | 18.125 | −0.875 |
| Ordered | 1.504077396776 | 8 | 8 | 140 / 148 | 17.5 | −1.5 |
| Ordered after shuffle | 1.504077396776 | 1 | 0 | 4 / 4 | 0.5 | −18.5 |

Each work below has 30 recoverable assignments. Cells show correct / reviewed. The final column gives the paired difference in correct assignments.

| Evaluation work | Count | Rarity | Ordered | Shuffled | Ordered minus count |
| --- | ---: | ---: | ---: | ---: | ---: |
| W1 | 19 / 20 | 19 / 20 | 13 / 14 | 1 / 1 | −6 |
| W2 | 19 / 20 | 18 / 19 | 18 / 19 | 0 / 0 | −1 |
| W3 | 19 / 20 | 15 / 16 | 19 / 20 | 0 / 0 | 0 |
| W4 | 19 / 20 | 19 / 20 | 16 / 17 | 0 / 0 | −3 |
| W5 | 19 / 20 | 17 / 18 | 19 / 20 | 2 / 2 | 0 |
| W6 | 19 / 20 | 19 / 20 | 17 / 18 | 1 / 1 | −2 |
| W7 | 19 / 20 | 19 / 20 | 19 / 20 | 0 / 0 | 0 |
| W8 | 19 / 20 | 19 / 20 | 19 / 20 | 0 / 0 | 0 |

Paired changes ranged from −6 to 0. W1 accounted for half of the loss. Across all works the number of excluded candidates tied with the last reviewed candidate was 48 for count, 15 for rarity, 10 for order and zero after shuffling. The minimum and maximum correct totals over all such tie permutations coincided for every method. The identities recovered within individual conditions can still change. Eight designed works and one shuffle give no estimate of population uncertainty.

There was little room for an improvement. Count filled every slot and its only errors were the eight forced collisions. In development, count and order both recovered 152 assignments. Evaluation included 90 interrupted or single-line queries, up from 61 in development. The fixed order rule could never recover those 90 queries, even with unlimited reviews. This dependence on the generated mix limits the comparison.

## Why the result changed with the damage

| Query shape | Available | Count | Rarity | Ordered | Shuffled |
| --- | ---: | ---: | ---: | ---: | ---: |
| Intact | 38 | 38 | 38 | 38 | 0 |
| Partly damaged | 32 | 16 | 26 | 32 | 0 |
| Two signs on each of two lines | 40 | 0 | 0 | 40 | 0 |
| Blank intervening line | 47 | 47 | 47 | 0 | 0 |
| One surviving line | 43 | 23 | 34 | 0 | 0 |
| Formula and one private pair | 40 | 28 | 0 | 30 | 4 |

- Two short lines share two pairs. Count needs three. Order accepts both pairs in sequence and rejects the reversed controls.
- A blank intervening line destroys adjacency. A single four-sign line can supply three pairs but no second line. Both shapes score zero under the ordered rule.
- A formula shared by all eight references has zero weight. It can still anchor the line next to one rare pair under the specified sum. All four shuffled hits were of this type.
- The eight absent collisions copy an intact query exactly. The text alone cannot separate them. Their inclusion largely determines the observed 8/240 (3.33%) absent rate. All other absent controls failed to reach the three unshuffled cutoffs.

Across individual queries, order gained 63 recoveries and lost 75 relative to count. Requiring two lines as an absolute filter sacrifices useful evidence here. The next test should reserve new works and compare a fallback for one-line and interrupted queries at the same false-suggestion ceiling. The mix of damage and shared formulas in real material remains unknown.

## Reproduction

An AI assistant designed, implemented and ran this study. No specialist reviewed it and independent reproduction is pending. The public example was seen before planning and excluded. No changes to the planned comparison were made after inspecting scores.

Run from the repository root with CPython 3.12.16, the version used here. Only the standard library is needed.

```sh
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python synthetic_study.py
python synthetic_study.py --evidence
```

The original example produced a two-way tie and then an empty list. All 13 tests in the study revision passed, including a direct comparison of all 7,680 baseline scores with the original matcher and an exhaustive check of 15,625 small passage pairs.

The [generator](../../synthetic_study.py) uses separate vocabularies for development (1927) and evaluation (2026). Work IDs are local to the split. Each reference concatenates six compulsory passage shapes and 24 uniform draws. Evaluation references have 58 to 64 lines including blanks. Each query has a companion from an absent work with matching line lengths and damage. Companions preserve distracting material, reverse short pairs or reproduce the first intact query in each block. Opaque query IDs use the split seed plus 10,000. One reference permutation per work uses the seed plus 20,000 and moves entire lines including blanks. Queries stay fixed.

[Scoring](../../bf01.py) uses reference frequencies only. Private pairs weigh log(9/2) and ubiquitous pairs weigh zero. Scores are rounded to 12 decimals. The evidence command prints 7,680 JSON lines. Each row contains the split seed, query ID, work ID, original results and shuffled results. Shared entries give the pair and its one-based query and reference lines. An alignment gives the first query and reference lines followed by the two pairs, or null if none qualify.
