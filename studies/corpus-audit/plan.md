# BF-02 · Do identical sign-code rows imply identical preserved evidence?

Project team, 21 December 2026. Starter task 1, separate from the synthetic ranking study BF-01. Exploratory input audit only.

## Exposure and scope

A preliminary search by a collaborator already revealed 1,000 distinct record IDs, missing join metadata, and an editorial link between BM.128072 and K.10395. The collaborator reported a four-row match in the exported sign codes (one-based rows 3–6 and 12–15 respectively), two X tokens, restoration markup and a possible side-label conflict. This known example is selected for demonstration. Exclude both records and linked aliases from any future blind evaluation using this development work. There are no withheld labels in this study.

Use only the eBL loader example at revision e5cf0afb5f42ae90920dc4a6b5b7b829a368ddf2, path ebl/fragments.json. Check exact bytes against the Git blob. Credit the data creators, observe CC BY-NC-SA 4.0 conditions for data and keep the file outside Git. Do not substitute a different archive or live catalogue.

## Frozen checks

- Inspect the whole example for ID coverage, ATF and sign fields, missing or empty entries, notes, joins, bracket and uncertainty markers, non-text lines and line-count mismatches. Count affected records. Treat these as syntax flags, never percentages of damaged tablets. Record example IDs and exclusions.
- Manually compare the four paired rows with their ATF context before computing overlap. Use the available structural headings and line references. If an alignment cannot be justified, set it aside with the reason. Do not guess sign boundaries.
- Primary measure is the number of the four equal code rows that remain fully comparable after screening both sides for gaps, modern completion and uncertainty. Secondary measure, where alignments permit it, is the number of *positions* of matching adjacent codes surviving in both, by row, with all gaps acting as boundaries. Compare to counting code positions blindly and to dropping X alone. Use an extra strict reading if partial damage is ambiguous. Report exactly what is and is not masked. No ranking.
- Prediction is a reduction. Unchanged support after a justified screen would weaken the concern. A skeptical alternative is that normalized spelling differences can still represent the same signs. Retain such cases for review. A synthetic gap flanked by two intact signs must yield no pair across it.
- Stop at this snapshot and this known comparison. No physical join, attribution, performance estimate or new discovery follows. Distinguish records, tablet witnesses, editorial links and independent evidence. A second reviewer should verify the mappings before use.
