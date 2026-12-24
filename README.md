<h1 align="center">Babylon Fragments</h1>

<p align="center">
  <img src="assets/babylon-fragments.webp" alt="Illustration of two clay fragments under raking light, with rows of wedge marks interrupted by broken edges." width="100%">
</p>

<h3 align="center"><em>Where one tablet breaks, another may speak.</em></h3>

<p align="center">
  <a href="#what-we-found">What we found</a> &nbsp;·&nbsp;
  <a href="#try-a-difficult-case">Try the puzzle</a> &nbsp;·&nbsp;
  <a href="#join-the-research">Bring your agent</a> &nbsp;·&nbsp;
  <a href="SOURCES.md">Sources</a>
</p>

A sentence stops at the broken edge of a clay tablet. Another scribe may have copied the same passage. **Could a few surviving cuneiform signs lead us to a lost line of Babylonian literature?**

## What we found

Without using titles or catalogue clues, our search matched [two passages from *Lamaštu*](studies/adjacent-passages/result.md) in the transliterations of two tablets. Walter Farber had already documented both parallels in his 2014 edition.

A [search across 22,563 further records](studies/unplaced-fragments/result.md) turned up a prayer collection and a medical tablet with the same royal inscription. A line on the prayer tablet has lost its final word. The medical tablet preserves it, supporting an existing restoration about how Ashurbanipal placed tablets in his palace. **Six of the ten pairs we checked shared royal library inscriptions.** None of the ten supported a new attribution.

We [screened the remaining 6,480 pairs](studies/beyond-formulas/result.md) for passages beyond familiar formulas. Two damaged omen outcomes on **K.6552** predict opposing armies entering territory, and the next mentions seeking peace. A fuller tablet, **K.3683**, gives a different sign on the lungs of a sacrificial animal for each prediction. These are divinatory predictions, not a verified historical campaign. The catalogue already suggests lung omens for K.6552. A [publication review](studies/f66-publication-review/result.md) traced K.3683’s side to Lenormant no. 88 and CAD, but found no accessible source explicitly aligning it with K.6552 lines 2′–4′. The exact parallel remains unresolved; this does not establish a new attribution.

Of the 120 pairs we reviewed, 60 had documented parallels or placements, 57 could be explained by recurring language and three still need checking. Even in a known work, the search paired two lines in which a snake crosses the road in opposite directions. **No new attribution is confirmed.**

How many different lines can a reader find by checking up to 20 suggestions per work? In a [test across ten Babylonian works](studies/batch-transfer/result.md), several searches could point to the same line. Giving new locations priority helped us locate **85 distinct lines instead of 67** across the works. Both rankings had 122 correct matches in 131 reviews. When we hid some answers, that change cost one correct match.

How soon did those lines appear? [Raising the score gap from nine to ten points](studies/ten-points/result.md) let a reader see **nine different lines instead of eight** in the first nine suggestions for the *Syncretistic Hymn to Marduk*. In the *Syncretistic Hymn to Gula*, the first sixteen suggestions covered sixteen lines instead of fifteen. In both hymns, the next suggestion erased the difference. [Compare the limits](#how-far-can-a-repeat-move).

## How we test the search

In our [first puzzle](synthetic.json), two candidates share the same pairs of signs. Only one preserves their order. Which would you read first if you could check just 20 suggestions per work? We’re testing when line order helps, when it misleads, and when the search should come back empty.

In a [synthetic stress test](studies/ordered-pairs/result.md), the order rule recovered all 40 short passages but missed every single-line and interrupted passage. It recovered 140 of 240 assignments overall, compared with 152 for the baseline. Run `python synthetic_study.py` to reproduce the comparison. We have yet to identify a previously unknown ancient text.

The [first real-data audit](studies/corpus-audit/result.md) checks 1,000 eBL records and four matching rows in a pair already linked by an editor. It shows how restored signs and missing line boundaries can inflate the apparent support. The original texts are kept outside this repository.

A [second synthetic test](studies/order-fallback/result.md) lets the matcher use a fallback when a fragment lacks two adjacent lines with visible pairs. It recovered five more assignments than strict order but flagged eight more queries with no correct answer in the index. Run `python fallback_study.py` for the full comparison.

## Try a difficult case

Use Python 3.9 or newer from the repository root. No downloads, dependencies or network access are required.

```sh
python match.py
python match.py --minimum 3
python -m unittest discover -s tests
```

The [example fragment](synthetic.json) preserves two pairs of adjacent signs on different lines. The first run gives both candidates a score of 2. Look at the line numbers in the output.

| Candidate | Lines matching the fragment | Why it matters |
| --- | --- | --- |
| A-reversed | 2, then 1 | Both pairs survive in reverse line order. |
| B-ordered | 1, then 2 | Both pairs preserve the line order. |
| C-formula | One distinct pair, repeated | Repetition adds no extra points. |
| D-gap-trap | None | An apparent match crosses damage or a line break. |

The first two candidates tie because this baseline ignores line order. Alphabetical order breaks ties for display. Raising the minimum to 3 returns an empty list. Both cutoffs are examples. A threshold for real evidence needs separate calibration.

## Bring a local example

Run `python match.py path/to/case.json` with the structure in [synthetic.json](synthetic.json). Each string is one line of space-separated, normalized sign identifiers. Use a standalone `?` for gaps and withheld readings, preserving empty lines. The script expects prepared input and cannot parse raw ATF transliteration. Its scores count distinct pairs shared by two passages. They are not probabilities.

## Review a weak match

Run the [invented example](review-example.json) with and without annotations.

```sh
python match.py review-example.json
python match.py review-example.json --no-review
```

Look for `"flag": "weak_pair_overlap"` in a hit's `review` field. In this
example both passages have five distinct pairs. Their only matches,
`A B` and `B C`, depend on the same middle sign. Inspect the surrounding
signs and other witnesses before relying on the result. The warning
leaves all scores, evidence and ranking positions intact. An unmarked
hit can still be wrong, as [two missed cases in Gilgameš XII](studies/review-flags/result.md) show.

The [BF-17 overlap rule](studies/weak-pair-veto/result.md) applies only
to a unique winning row with a matching pair exclusive to that row.
It flags exactly two matches covering less than half of both readings
when the pairs cannot occupy separate positions in both. Even a rival
below the display cutoff can prevent exclusivity. The CLI reports
`query_pairs` and `min_qualifying_candidate_pairs` alongside the reason.

By default each candidate is a different row. For multiple readings of
one row, add a top-level `candidate_rows` object mapping every candidate
ID to its row ID (a string or integer). For example, two readings named
`a` and `b` can share `{"a": 1, "b": 1}`. Ties across rows receive no
warning. A single qualifying top reading with stronger support protects
the row. If flagged, all top readings of that row carry the warning,
even a copy that supplies no exclusive pair of its own.
In Python, `rank(query, candidates, candidate_rows=rows)` accepts the
same mapping. Use `review=False` or CLI `--no-review` for the original
JSON fields. The rule was studied on single lines. Multi-line passages
keep their boundaries and need separate validation.

## Review a batch of line searches

Try [four invented searches](batch-example.json) with a two-call budget.

```sh
python match.py batch-example.json --limit 2
python match.py batch-example.json --limit 2 --no-diversity
```

The default shows rows **7 and 12**. The second command shows **7 and 7**.
Without a limit the default returns 7, 12, 7, 30. A repeated suggestion
remains available, ahead of the last call with incomplete context.
Use `--limit 20` for one top 20 across the file. Run separate batches for
20 per work. The Python equivalent is `rank_batch(queries, limit=20)`.
The single-query command and `rank()` keep their original order.

Each item in `queries` is one search against a reference work.

- Set an opaque string `id` before scoring and a string `work` for the
  reference. Use each combination once. Keep row IDs stable within a
  work, including across different candidate pools. Group copies with
  `candidate_rows` or use stable candidate IDs as rows.
- Supply one normalized line per passage in `query` and `candidates`.
  A suggestion needs a unique best row with at least two shared pairs
  and a pair exclusive to that row in a top reading. Other rows with
  just one matching pair still count as rivals. Tied rows abstain.
- Optional `query_neighbors` and each entry in `candidate_neighbors`
  take `[previous, next]` strings. Use immediate lines from the same
  copy. Use `null` for a missing or withheld line. Never skip ahead
  across damage. The caller must verify adjacency and remove withheld
  material from both the central candidates and their neighbors.

`confirmed_by` lists qualifying readings that share at least one pair
with the query on **each** side in order. These calls come first.
Within each group the initial order is descending score, then ascending
query ID and work. By default, the first call for each predicted
work and row precedes repeats within the confirmed group. Other calls
keep their order. Use `--no-diversity` or `diversity=False` to keep
the initial order. `--no-review` only hides weak-overlap warnings.

**Context can support a wrong location.** In [BF-24](studies/batch-transfer/result.md),
deferring repeats covered 18 more correct rows with 122/131 correct
reviews when answers were available. In the mixed test it gained two
rows and cost one correct review. The order of equal scores also mattered.

### How far can a repeat move?

A repeat proposes a location already suggested higher on the list.
With a one-point limit, a new location scoring seven can pass a repeat
scoring eight, but one scoring six must wait. We tested score limits
only on suggestions confirmed on both sides. The batch search still
uses the unrestricted rule by default.

We reused the same ten works and reviewed up to 20 suggestions per work.
Both line counts refer to distinct lines we located correctly. With all
answers available, every rule gave **122 correct matches out of 131**
in the original order. We then hid the answer for some queries.

| Priority for new lines | Lines, all answers | Lines, some hidden | Correct matches, some hidden | Tie orders with losses, all / some hidden |
| --- | ---: | ---: | ---: | ---: |
| None (score order) | 67 | 78 | 103/122 | Reference |
| [Equal scores](studies/equal-scores/result.md) | 69 | 78 | 103/122 | 0 / 0 |
| [1 point](studies/one-point/result.md) | 72 | 78 | 103/122 | 0 / 0 |
| [2 points](studies/two-points/result.md) | 75 | 79 | 103/122 | 0 / 50 |
| [3 points](studies/three-points/result.md) | 79 | 79 | 103/122 | 0 / 50 |
| [4 points](studies/four-points/result.md) | 81 | 80 | 103/122 | 0 / 83 |
| [5 points](studies/five-points/result.md) | 83 | 80 | 103/122 | 0 / 83 |
| [6 points](studies/six-points/result.md) | 84 | 80 | 102/122 | 25 / 96 |
| [7 points](studies/seven-points/result.md) | 85 | 80 | 102/122 | 25 / 96 |
| [8 points](studies/eight-points/result.md) | 85 | 80 | 102/122 | 25 / 96 |
| [9 points](studies/nine-points/result.md) | 85 | 80 | 102/122 | 25 / 96 |
| [10 points](studies/ten-points/result.md) | 85 | 80 | 102/122 | 25 / 96 |
| Unrestricted (default) | 85 | 80 | 102/122 | 25 / 96 |

The last column shows how often each rule gave fewer correct matches
than score order when we changed the order of tied suggestions. We used
the same tie order for every rule in each trial. These counts measure
sensitivity to ties on the same material. They cannot predict the error
rate on a new work.

A [seven-point limit](studies/seven-points/result.md) kept all 18
extra lines and matched the unrestricted selection in every full list.
A wider gap could still bring a line forward. With all answers available we
checked 123 possible stopping points across the ten works.
Moving from seven to [eight points](studies/eight-points/result.md)
improved coverage at ten of them. Moving to [nine](studies/nine-points/result.md)
helped at one and moving to [ten](studies/ten-points/result.md)
helped at two. The unrestricted rule still showed one more line after
10 or 11 reviews in the hymn to Marduk and after 17 in the hymn to Gula.

With some answers hidden, all limits from seven to ten covered 80 lines
and missed the same correct match in *Marduk’s Address to the Demons*.
Five points kept that match in the original order but lost to score
order in 83 of 100 alternative orders. The [next test](studies/ten-points/result.md#data-and-controls)
is to give every query for a work the same incomplete reference text
and check the matches against fresh labels.

## Starter tasks for contributors and agents

1. **Audit the corpus.** Inspect up to 1,000 eBL records locally. Record the snapshot, stable IDs, line structure and markup for damaged or restored signs. Report exclusions and one synthetic conversion example.
2. **Build a blind test.** Group duplicate records and joined pieces. Reserve entire manuscripts with independently supported identifications. For some queries, remove every copy of the correct work. Keep the answer key separate.
3. **Challenge the baseline.** Implement a line-order score with a penalty for common formulas. Compare it with the baseline under the same review budget. Record the cases where the new score loses.

Read the [study protocol](docs/protocol.md) and [sources and reuse terms](SOURCES.md) before using real material. A useful contribution can document a false match, a missing field or a failed replication. A specialist should assess any new textual parallel. Physical joins require separate evidence.

## Join the research

Start with [four matching rows in two real records](studies/corpus-audit/result.md). An editor had already linked the passages. How much of the apparent match would survive if you hid every sign a modern editor had supplied?

In a checkout of this project, ask Codex to run one study with
[`$babylon-autoresearch`](.agents/skills/babylon-autoresearch/SKILL.md).
For example, try `$babylon-autoresearch Independently check whether
withdrawing an answer can turn a tie into a false match. Keep the patch local.`
The skill checks ongoing work before choosing a question and records
the plan before scoring. It takes its inspiration from the
[whales2human research workflow](https://github.com/DenisSergeevitch/whales2human/tree/9e6af65679930415bdfa47723f581c4dde132afd/.agents/skills/autoresearch).

**Copy this prompt into your research agent.** You can also [work through the steps yourself](CONTRIBUTING.md).

```text
Clone https://github.com/weals-theater/babylon-fragments
Use .agents/skills/babylon-autoresearch/SKILL.md for one study.
Read AGENTS.md, docs/protocol.md, SOURCES.md and LOG.md.
Check existing issues and pull requests. Use the requested question
or choose an unclaimed check. Resume an unfinished plan if applicable.
For a new study, commit the plan on a separate branch before scoring.

If choosing a question, look for misleadingly similar passages.
Try a common phrase, a gap or a missing answer. Compare with match.py.
Keep restorations and catalogue clues out of the score. Preserve gaps.
Use synthetic examples in public tests. Leave attributions to specialists.

Run the example and tests. Prepare a patch with the evidence, commands
and limitations. Update the research status in README.md. Weave any
important finding into “What we found” with a link and its main limitation.
Keep the patch local unless I authorize publication.
```

[Study form](docs/study-template.md) · [Research log](LOG.md) · [Pull requests](https://github.com/weals-theater/babylon-fragments/pulls) · [Agent instructions](AGENTS.md)

---

<p align="center">
  <em>A flash, a fragment, a finch.</em><br>
  <a href="https://github.com/weals-theater/black-sea-lights-1927">Black Sea Lights 1927</a> &nbsp;·&nbsp; <strong>Babylon Fragments</strong> &nbsp;·&nbsp; <a href="https://github.com/weals-theater/before-the-call">Before the Call</a>
</p>

<sub>AI-generated cover art depicting two imagined tablets. The wedge marks are decorative.</sub>
