# BF-08 · Can two matches depend on one sign?

**2026-12-22 · Babylon Fragments · Codex · Exploratory plan**

In the invented reading `A B C`, both `A B` and `B C` count towards the minimum
in [match.py](../../match.py). They reuse the middle position. Does refusing
such support preferentially remove wrong locations? It may just penalize
short correct readings. [BF-05](https://github.com/weals-theater/babylon-fragments/blob/d67d9d48a7313fbe63d3e606cf96b9fa7f36d8d6/studies/masked-retrieval/plan.md) fixed two flanks
around a gap. [BF-06](https://github.com/weals-theater/babylon-fragments/blob/d67d9d48a7313fbe63d3e606cf96b9fa7f36d8d6/studies/gilgamesh-lines/result.md) and
[BF-07](https://github.com/weals-theater/babylon-fragments/blob/d67d9d48a7313fbe63d3e606cf96b9fa7f36d8d6/studies/gilgamesh-margin/result.md) varied the cutoff and lead. This check
keeps the ranking fixed and tests the actual sign positions in its winners.

## Inputs fixed before scoring

I read PRs 1–7, including the XII results, and inspected source metadata,
grouping notes and omission counts. No new retrieval outcomes have been
inspected. The editions are public, without an external blind. Use these
eBL displays retrieved on 2026-12-22 for local noncommercial analysis.
Keep inputs and individual outcomes private. Credit the eBL editors and
observe [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/).

| File | Source | SHA-256 |
| --- | --- | --- |
| XI.json | [Gilgameš XI](https://github.com/mitchhs12/gilgamesh_ds/blob/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw/Standard_Babylonian_XI.json) | `e518fae2b45e8133ea44129ee48592c07febee5125e7645280e297b6bcf13924` |
| XII.json | [Gilgameš XII](https://github.com/mitchhs12/gilgamesh_ds/blob/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw/Standard_Babylonian_XII.json) | `3b5235454484f04f72989612f4c38529eae6837a7f6e480134c9b040d55eb727` |
| ishtar.json | [Descent of Ištar](https://www.ebl.lmu.de/api/texts/L/1/8/chapters/Standard%20Babylonian/-/display) | `6a8e0e96b70f786c89ca5d83bd72f50cac5cd8efa0490685f4d92a6123294055` |

**Primary** · XI. Repeat separately on Ištar and on the exposed XII sample.
Stop on hash drift, an unresolved split conflict or failure to recover
BF-06's 86 queries, 17 right, 17 wrong and 37 missing-row alerts in XII.

## Fixed comparison

1. Keep Library readings only. Exclude records with omitted words. Check
   sample tokens manually before scoring. Use BF-06 literal parsing, with
   a boundary for every rejected word or nonword. Require two distinct
   visible within-line pairs. Group by provenance, period and numeric
   siglum stem. Audit museum IDs and joined pieces. Withhold the entire
   family and require an eligible counterpart at that row outside it.
2. Use only sign tokens for scoring. Take the maximum distinct shared
   pair count from one reading per display row. Keep a unique best row
   with at least two pairs. Abstain on ties. For the challenger, keep
   that row only if a single top-scoring reading supports the **same two
   distinct pair types** at non-overlapping positions in both texts.
   Try all occurrences. Do not pool readings, break ties or promote a
   runner-up. Compare also with a simple minimum of three.
3. Repeat on exactly the same queries after removing every copy of the
   target row. Separately, use only Ištar for either Gilgameš tablet
   and only XI for Ištar, excluding the entire correct composition.
   Count unique false alerts and any above-cutoff hits before the veto.
4. For XI predict a larger **fraction** of wrong locations removed than
   correct ones lost, and fewer unique alerts after row removal. A tie,
   reversal or no drop weakens the prediction. An empty denominator is
   inconclusive. Report counts, abstentions, results within score two
   and variation by family. Inspect a surviving false hit structurally
   if available. Stop after these comparisons without tuning.

Readings share rows and families. The two Gilgameš tablets share a work.
Two works cannot establish out-of-sample precision. A different display
row can still contain a real parallel. Attribution requires specialist review.
