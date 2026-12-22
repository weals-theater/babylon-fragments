# BF-04 · Which passages recur across two consecutive lines?

22 December 2026 · AI research assistant · Exploratory discovery study

## Question and prior exposure

Can we recover cross-record passages in the eBL example from two consecutive rows of surviving transliteration, without a catalogue hint? We expect a few more such pairs in the printed order than after shuffling lines within the same records. Repeated formulae, lists, duplicate witnesses and editorial choices could explain every hit. A pair need not represent two independent tablets.

The first three open contributions were checked. BF-01 and BF-03 used invented examples. BF-02 exposed the input format, the known BM.128072 / K.10395 pair and several editorial leads. We have seen that case and heard about links involving K.11094, K.11098, 1881,0204.260, 1880,0719.189 and 1848,0720.121. Exclude all seven IDs before comparing. There is no blind evaluation, no trained model, and no held-out assignment to a work. Reserve any hits here for development only. The parallel BF-05 experiment studies masked queries, not this discovery screen.

## Locked comparison

- Use the unmodified 1,000-record electronic Babylonian Library example at e5cf0afb5f42ae90920dc4a6b5b7b829a368ddf2, file ebl/fragments.json, Git blob 318d172babc654ac04866f2bdd4b75c6e618f466. Observe CC BY-NC-SA 4.0 data terms, keep all text private and publish only code, aggregate counts, identifiers, position references and original analysis.
- No metadata in scores. Compare literal, case-sensitive, subscript-preserving sign readings within unambiguous ATF runs. Preserve boundaries at restorations, damage, uncertain signs, unknowns, numeric material and unsupported constructs. Treat a structural line (including rulings), a blank, or an unusable row as a barrier. Do not treat comments and parallel-reference metadata as readings. Manually check examples and failure cases before searching. Record the exact conservative parser choices and losses.
- Examine every unordered pair of distinct surviving record IDs. A primary hit needs a shared contiguous triplet of readings on one line and a different shared triplet on the very next line of both records in the same order. Require at least four distinct readings across the two triplets. Count a record pair only once regardless of the number of windows. Record the number of qualifying window pairs separately. No joining across an intervening blank or heading.
- Repeat with the second window reversed as a counterexample and with 100 shuffles (Python Random, seed 192712) of whole candidate text rows independently within each record, keeping structural boundary slots, line counts and within-row content. Report the distribution of counts. Failure to exceed the shuffled range weakens the descriptive claim. There is no calibrated chance model, independence guarantee or significance claim.
- In a secondary search count ID pairs sharing any single contiguous run of at least six readings containing at least four distinct ones. Use this to find cases that the two-line rule misses. Do not retune the thresholds. Compare the sets.
- For review, take at most the first ten primary ID pairs in descending number of qualifying window pairs then lexicographic ID order, plus at most the first five secondary-only pairs ranked by maximum run length then IDs. Reveal metadata after freezing the shortlist. Inspect both ATF contexts and look for known links, different genres, aliases, editorial notes, standard formulae and published evidence against novelty. Label unverified matches as screening leads only. Do not propose a physical join, translation, date or attribution. Record unsuccessful searches and the limits of external verification.

## Stopping and reporting

Stop after these comparisons and the bounded review. One record pair changes the total by one. Tiny or dependent clusters are not generalizable. Report every exclusion, exact commands, software, sources and any changes to the plan. Require manual philological review before escalating a candidate. No answer key or catalogue fields may enter the ranking.
