# BF-05 · A unique hit can appear when the source disappears

22 December 2026 · [Prior plan](plan.md) · [Code](../../masked_retrieval.py) · [Input terms](../../SOURCES.md)

We hid one readable position in each of **192** records from a real eBL sample. With the source present, the two-pair rule tied on four queries. After removing each source and its linked records, all four ties turned into apparently unique matches. Requiring both pairs to flank a single readable position in the same row kept **one** of those four matches. That remaining record supplied the correct hidden code.

One success is too little to estimate restoration accuracy. The other three cases show how an index can make a suggestion look unique by omitting a competing record. We do not know whether the surviving records preserve genuine parallels, recurring formulas, or coincidental overlap.

## What the two rules see

Take an invented row `A B C D E` and hide C. The [baseline](../../match.py) searches for the two distinct ordered pairs A B and D E anywhere in one record. Its index could find D E near the top of a tablet and A B at the bottom. The stricter rule requires `A B _ D E` with one readable middle code on a single row. Neither rule can see the hidden target during lookup. After retrieval we can compare the alternative middle code with the known answer.

| Reference condition | Queries | Pair rule, zero / one / multiple | Flanking rule, zero / one / multiple | Flanking rule after exchanging pairs, any |
| --- | ---: | ---: | ---: | ---: |
| Original record present | 192 | 0 / 188 / 4 | 0 / 191 / 1 | 0 |
| Remove original record | 192 | 188 / 4 / 0 | 191 / 1 / 0 | 0 |
| Remove entire component, primary | 192 | 188 / 4 / 0 | 191 / 1 / 0 | 0 |
| First query per component, remove entire component | 180 | 176 / 4 / 0 | 179 / 1 / 0 | 0 |

The totals count records per query. Each eligible query carries equal weight. Conditions reuse the same sample.

- **Primary test.** The share of queries needing review fell from 4/192 (2.08%) to 1/192 (0.52%). Three queries lost a hit, one kept a hit and none gained a hit. The observed decrease met the planned halving threshold. Three discordances are weak evidence. A single query moves the primary rate by 0.52 percentage points.
- **Review burden.** With the source present, there were 196 candidate records in total under the pair rule and 193 under the flanking rule. After component removal the totals were four and one. Every surviving record was one side of an earlier tie. Thus a unique result can depend on what the collection omits.
- **Adverse control.** Exchanging the two pairs left baseline results unchanged for every query. The flanking rule found no exchanged match. On the single retained original-order query the middle code agreed. There were zero conflicting or different guesses. One unambiguous guess falls below the planned 20-guess threshold for interpreting recovery.
- **Counterexample.** The [invented test cases](../../tests/test_masked_retrieval.py) include a unique remaining record with the wrong middle code and a single record offering two incompatible middle codes. The second case must abstain. No such disagreement occurred in the one real suggestion.

## Where the 192 cases came from

The [eBL example](https://github.com/ElectronicBabylonianLiterature/transliterated-fragments/blob/e5cf0afb5f42ae90920dc4a6b5b7b829a368ddf2/ebl/fragments.json) contains 1,000 records. It was retrieved on 22 December 2026 through GitHub at the revision in the plan. This convenience sample was already exposed in [BF-02](https://github.com/weals-theater/babylon-fragments/pull/2). There is no training or test split and no estimate for a broader corpus.

| Row screen, in order | Count |
| --- | ---: |
| Candidate text rows across all records | 26,673 |
| Excluded because line labels fell outside the grammar | 63 |
| Excluded because of markup or complex units | 22,647 |
| Excluded for incompatible unit counts or unknown positions | 307 |
| Retained rows before record exclusions | 3,656 |

The input reader skips blank lines, headings, dollar lines, notes and parallel metadata. It preserves trailing empty sign rows. It accepts only simple word and sign units on numbered rows, allowing a standalone bracketed ellipsis at either edge. Before scoring, the analyst inspected four examples each from the three rejection categories, short retained rows, longer rows with masked slots, and longer rows with all codes eligible. The inspection caught no reason to change the plan. It cannot validate all alignments. We require the same number of units and codes, with corresponding unknowns. The reader marked 3,781 positions as boundaries because they contain an X or lack a simple ABZ identifier. Every window stays inside one accepted row.

The grouping pass produced 949 components including 35 with multiple records. It links matching CDLI or British Museum numbers, equal ATF or sign strings, exact internal record IDs cited in note text, and shared intact ten-code runs. Links are transitive. The last rule can exclude true parallels and uses the full original material for grouping. Removing only the source tests sensitivity to that choice. Incomplete metadata can leave aliases or related material in the pool.

We removed the two previously examined BF-02 records and their components (two records total). Of 998 remaining records, 559 supplied no eligible pair. Of 439 searchable records, 247 lacked an eligible query. The remaining 192 provided the lower median eligible five-code window per record in input order, requiring different outer pairs. These came from 180 components. There was no optimization for rarity or correctness.

## Limits and next test

The middle slots were artificially hidden in readable material. Real breaks need not leave one clean slot. Only 13.7% of candidate rows passed the strict screen. This favors simple spellings and can conceal alternative matches. Removing a record component cannot guarantee that every copy of its work is absent. The positive control retrieves the exact source by construction. The comparison tests software behavior and the risk of taking a unique suggestion at face value. It cannot identify an ancient work or establish a physical join.

Next, ask a curator to separate formulaic lines, related witnesses and genuine absent-work cases on fresh material. Compare the two rules at similar recovery on independently verified positives. A method that simply abstains everywhere could reduce review burden without helping a reader.

## Reproduce

Use the standard library and CPython 3.12.16. Place the exact linked GitHub file outside the checkout as `../fragments.json`. The command checks its Git blob before parsing. No source text, answers or case-level results are published.

```sh
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
python masked_retrieval.py ../fragments.json --verify
```

The extra verification compares the fast index with the original ranker and with a direct scan in both pair orders. All 192 queries passed both checks. The five new tests passed, as did the existing example and baseline tests. An AI assistant implemented and ran the check without changing the planned outcomes. The software checks use the same parser and data. Independent philological review remains outstanding.
