# BF-03 · Five more recoveries came with eight more absent queries flagged

**2026-12-21 · [Prior plan](plan.md) · [BF-01 result](../ordered-pairs/result.md) · Synthetic cases only**

The fallback failed the planned criterion. It recovered **146 of 240** assignments versus 141 for strict order, gaining in three works and tying in five. It flagged **24 of 240** absent queries versus 16. Increasing the number of difficult single-line controls alone reversed the observed gain. The comparison with count was sensitive to tie order.

## What changed

BF-01 discarded every single-line and interrupted query. The hybrid keeps the ordered score whenever adjacent query lines each contain a visible pair. Otherwise it requires three distinct shared pairs and halves the BF-01 rarity sum. A failed ordered comparison never triggers a retry.

Each block contains an indexed and an absent work with 30 queries each. One intact absent query per block duplicates a positive exactly. The new single-line controls share a four-sign run and differ in an isolated sign beyond a gap. A pair-based matcher cannot distinguish this change. The formula controls preserve a ubiquitous first line and one private pair on the next line. The ordered maximum is unchanged when the last sign changes.

## Primary comparison

Development and primary evaluation each used one difficult single and one difficult formula per block. Cutoffs are the lowest positive development scores admitting at most 24 of 240 absent queries, including ties. All methods used identical pools and a maximum of 20 reviews per indexed work. Absent counts measure queries with any qualifying suggestion **before** that cap. Correct assignments and reviews are counted **after** the cap.

| Method | Fixed cutoff | Development absent | Evaluation absent | Correct / reviewed | Correct under any boundary tie order |
| --- | ---: | ---: | ---: | ---: | ---: |
| Count | 3 | 24 | 24 | 145 / 160 | 136–152 |
| Rarity | 4.512232190329 | 16 | 16 | 142 / 158 | 142–147 |
| Ordered | 1.504077396776 | 16 | 16 | 141 / 156 | 140–143 |
| Ordered after shuffle | 1.504077396776 | 4 | 3 | 7 / 10 | 7 |
| Hybrid | 1.504077396776 | 24 | 24 | 146 / 160 | 145–152 |

The hybrid recovered 24 of 62 single-line and 32 of 33 interrupted queries. It displaced all 51 formula assignments previously recovered by order. Both rules recovered all 25 intact, 34 partial and 31 short queries. Consequently the gain was just five assignments. The hybrid improved by 0.625 per work over order and 0.125 over count. The work-level changes relative to count were 0, −1, 1, 1, 0, 0, 0, 0. The bounds rule out a reversal against order in this setting, but allow one against count.

## What happened as absent works became harder

Only the specified absent queries changed. Numbers in the first column give hard singles and hard formulas per block. Each subsequent cell gives **correct / reviewed** followed by **absent queries flagged out of 240** in parentheses.

| Singles, formulas | Count | Rarity | Ordered | Shuffled | Hybrid |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0, 0 | 152 / 160 (8) | 147 / 155 (8) | 143 / 151 (8) | 7 / 9 (2) | 152 / 160 (8) |
| 1, 1 | 145 / 160 (24) | 142 / 158 (16) | 141 / 156 (16) | 7 / 10 (3) | 146 / 160 (24) |
| 5, 1 | 140 / 160 (56) | 123 / 160 (48) | 141 / 156 (16) | 7 / 10 (3) | 138 / 160 (56) |
| 1, 5 | 140 / 160 (56) | 142 / 158 (16) | 128 / 160 (48) | 7 / 13 (6) | 146 / 160 (56) |
| 5, 5 | 138 / 160 (88) | 123 / 160 (48) | 128 / 160 (48) | 7 / 13 (6) | 138 / 160 (88) |

| Singles, formulas | Hybrid minus ordered, W1 through W8 | Mean | Hybrid tie bounds | Ordered tie bounds |
| --- | --- | ---: | ---: | ---: |
| 0, 0 | 1, 0, 1, 2, 0, 0, 1, 4 | 1.125 | 152 | 143 |
| 1, 1 | 0, 0, 0, 1, 1, 0, 0, 3 | 0.625 | 145–152 | 140–143 |
| 5, 1 | −1, 0, −2, 0, 1, 0, −2, 1 | −0.375 | 122–152 | 140–143 |
| 1, 5 | 3, 3, 2, 3, 2, 0, 1, 4 | 2.25 | 145–152 | 113–143 |
| 5, 5 | 2, 3, 0, 2, 2, 0, −1, 2 | 1.25 | 122–152 | 113–143 |

The observed reversal under extra single-line controls depends on tie order. The increase in absent suggestions occurs before tie breaking. Every new hard control triggered a hybrid suggestion. Its rate rose from 10% to 23.3% under either shift and to 36.7% under both. Adding only formula controls left the hybrid's reviewed total and correct count unchanged, hiding the increase in flagged absent cases.

These are five views of the same eight evaluation blocks. The difficulty levels were imposed by design. They provide no estimate of real-world prevalence or retrieval accuracy. A next test should measure collision rates by damage pattern on separately curated witnesses before selecting a rule for real use.

## Reproduction and provenance

The [v2 generator](../../fallback_study.py) uses the [BF-01 scorer and review code](../../synthetic_study.py). Development seed 3101 and evaluation seed 3102 have distinct works and sign vocabularies. IDs and reference shuffles use separate streams with offsets 10,000 and 20,000. All 480 queries per split were included against all eight references. Evaluation references have 54–60 lines. No real labels, corpus data or historical claims enter this experiment.

An AI assistant designed and ran the study with the BF-01 results known. No plan changes or retuning followed inspection. Independent reproduction and specialist review remain pending. Run from the repository root with CPython 3.12.16 and the standard library.

```sh
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python synthetic_study.py
python fallback_study.py
```

All 21 tests in the combined checkout passed, including five from the separate corpus audit. The original tie and empty list were reproduced. Extracting the shared scoring function left both BF-01 summary and evidence output byte-identical. The final command gives all per-work counts and bounds. To inspect one setting's original and shuffled line evidence, run the following command with the two control counts of interest.

```sh
python -c 'from fallback_study import generate, score_tables; score_tables(*generate(3102, 1, 1), 3102, trace=True)'
```
