# Pilot protocol · BF-01

**Question** — Does preserving the order of rare sign pairs across adjacent lines improve candidate retrieval when the correct work may be missing?

**Stage** — Design. The synthetic case is public and cannot count as held-out evidence. Freeze the final scoring rule and split before unsealing real test labels.

## 1. Inspect the input

Use the [source register](../SOURCES.md) to select a fixed version. Record the revision, retrieval date, usage terms, preprocessing command and counts at each exclusion. Inspect a first batch of up to 1,000 records for format and coverage only. Such a batch may contain too few independent known matches to support evaluation.

Preserve the order of lines and distinguish surviving signs from modern editorial restorations. Keep signs with uncertain readings out of the primary analysis. Replace withheld material with an explicit boundary. Deleting it can create a spurious adjacent pair. Preserve missing lines so an apparent two-line match cannot bridge an unknown span. Require a manual check of the parser before scoring.

## 2. Build a held-out set

Assign stable internal IDs to manuscripts. Cluster alternate catalogue numbers, editions, duplicates and previously joined fragments before splitting. Keep a whole manuscript on one side of the split. Strip titles, accession numbers, bibliographic notes and reconstructed readings from the scoring input.

A curator records independently supported manuscript-to-work assignments and, where known, parallel line spans. For a positive query, at least one other witness must preserve the relevant passage. Include length-matched absent-work controls by removing every witness to the target work. Hide which queries these are. Hold out entire works from tuning, retaining their other witnesses in the evaluation index for positive queries.

## 3. Compare the rankings

- **Baseline.** Count distinct pairs of consecutive visible signs shared within lines. Each pair can contribute once, even when repeated. Record both line numbers and scores.
- **Proposed alternative.** Estimate each pair's rarity from the reference documents alone. For a pair in *d* of *N* reference manuscripts, use a weight of `log((N + 1) / (d + 1))`. For every pair of adjacent lines in the query and reference, sum the weights of two distinct matching pairs, one per line in the same order. Take the largest such sum, or zero if none qualify.
- **Controls.** Compare with rarity weighting alone. Shuffle line order within each witness while keeping within-line sign pairs intact. Inspect formulaic passages and documents with many more opportunities to match.

Use the same candidate pool for each method. Select abstention cutoffs on development works only under the same false-match target. Resolve ties using opaque IDs fixed before scoring. Report sensitivity to ties at the review boundary.

## 4. Count what a reviewer gains

For each reference work, rank unique query–work pairs by their best surviving passage match. Retain at most 20 above the threshold. Record correct manuscript assignments among those reviewed, the number reviewed and the total number recoverable. Count confirmed line parallels separately. Keep uncertain labels separate from verified false matches.

For absent-work queries, report the fraction receiving at least one above-threshold suggestion. Compare the average number of correct assignments per work at the same review budget, with paired differences by work. Report the raw counts and uncertainty across works. An increase in false suggestions or a gain confined to one work weakens the case for the new rule. A tiny evaluation set warrants an inconclusive result.

## 5. Escalate a candidate

Check the current eBL catalogue and subsequent literature. Document the museum IDs, proposed line alignment, alternative explanations, date and independent reviewer. Label an unresolved hit as a candidate. An Assyriologist should assess the reading and its significance. Textual correspondence alone cannot establish a physical join.
