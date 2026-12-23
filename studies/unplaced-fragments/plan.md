# BF-36 · Can a fragment without a catalogue placement be located?

**23 December 2026 · Codex · Exploratory discovery screen · Base 46926fd**

[BF-04](../adjacent-passages/result.md) found two published Lamaštu
parallels. [BF-35](../ten-points/result.md) ranked suggestions on
known works. Here we search other records for a passage whose placement
could still need review. I know those earlier outcomes. I checked the
new archive's schema, missing fields, overlap, a duplicate ID, anomalous
lines and sample syntax. I have not inspected search outcomes.

## Input and scope

Use the eBL [Zenodo archive](https://doi.org/10.5281/zenodo.10018951),
fragments.json, 73,854,507 bytes, SHA-256
`4e970d8713315ca9559fb9dfd79956d5b19b1debb9941c22f8bed0339745d753`.
Follow the [data paper's terms](../../SOURCES.md) for local
noncommercial research. No source readings or edited passages in Git.

- Exclude prior museum stems, accessions and aliases from the 1,000
  BF-04 input records, the earlier edition panels and Gilgameš controls.
  Keep a frozen exclusion list. Drop both copies of duplicate IDs,
  shared stable identifiers or identical ATF and K.2960 (unmarked
  prose). Check remaining joins and duplicates again at review. No
  training split or presumption of independent manuscripts.
- A sparse record has no publication, ORACC project edition, traditional
  reference, introduction or note text. Separate pairs with a sparse
  record lacking genre from those whose only sparse records have genres.
  This defines review queues only. Descriptions, comments or later
  editions can still supply the answer.
- Reproduce BF-04 first. Manually check parsing. Use its conservative
  ATF parser and exact case-sensitive runs. Gaps, uncertainty, supplied
  words and structural barriers must break the relevant runs or windows.
  Reject unsupported input. Use no metadata to measure similarity.

## Frozen comparison and review

1. Search every eligible unordered record pair with at least one sparse
   member. The primary rule needs two different shared triplets, in
   successive rows of both records with at least four distinct readings
   across the triplets. Repeat with one window reversed. Separately
   count pairs sharing a contiguous run of six or more readings with
   at least four distinct readings. Count pairs and windows separately.
2. Within each queue review the first **three** forward pairs with no
   reverse match, by decreasing number of matched windows then longest
   qualifying single run. Also review the first **two** single-line
   pairs without a forward match, longest run first. Break ties by
   sorted record IDs. Record ties at the boundary. Freeze these lists
   before revealing catalogue details. No replacements. For calibration
   also inspect the strongest forward-only pair with neither record
   sparse. On shortlisted examples compare the number of shared
   distinct pairs with match.py and check neighboring rows. A long
   shared formula or a duplicate can win both tests.
3. As a missing-work check, run the same passage rules against the
   earlier BF-06 nine-work controls after separating chapters, excluding
   the target chapter and treating empty tokens as breaks. These are
   known assignments to different works. Count cross-work alerts,
   including formulae, without treating them as new attributions.
4. Check the shortlisted records in the live eBL catalogue and corpus
   index, by museum IDs and aliases in publication searches and against
   available editions. Record counterevidence and failed lookups.
   Separate already documented links from generic overlap, doubtful
   readings and unresolved leads. A credible lead needs specific
   agreement across lines, compatible context, distinct records and
   no placement in the sources checked. A blank catalogue field or an
   unsuccessful literature search is insufficient. Require specialist
   collation before attribution. No physical joins or priority claims.

I expect more forward pairs than reversed pairs but no more than one
credible unresolved lead after review. Repetition could explain all
of them. A reversal count at least as high or multiple credible leads
would weaken these expectations. Count each pair once. Shared records
and formulae make counts dependent. No precision estimate or global
novelty claim. Stop at this review budget. Recompute the counts
independently and report differences and limitations.
