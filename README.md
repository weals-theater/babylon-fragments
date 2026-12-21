# Babylon Fragments

**Could a few surviving signs on a clay tablet preserve a line lost from another copy?** This project tests how well software can find candidate parallels in transliterated Babylonian literature when many fragments have no known match.

The first experiment gives a reviewer a budget of 20 candidate pairs per work. Can two rare sign sequences in the same line order help a reviewer recover more genuine parallels than a simple count of shared signs in pairs?

**Status** — In a [synthetic stress test](studies/ordered-pairs/result.md), the order rule recovered all 40 short passages but missed every single-line and interrupted passage. It recovered 140 of 240 assignments overall, compared with 152 for the baseline. Run `python synthetic_study.py` to reproduce the comparison. No ancient text has been identified.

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

## Starter tasks for contributors and agents

1. **Audit the corpus.** Inspect up to 1,000 eBL records locally. Record the snapshot, stable IDs, line structure and markup for damaged or restored signs. Report exclusions and one synthetic conversion example.
2. **Build a blind test.** Group duplicate records and joined pieces. Reserve entire manuscripts with independently supported identifications. For some queries, remove every copy of the correct work. Keep the answer key separate.
3. **Challenge the baseline.** Implement a line-order score with a penalty for common formulas. Compare it with the baseline under the same review budget. Record the cases where the new score loses.

Read the [study protocol](docs/protocol.md) and [sources and reuse terms](SOURCES.md) before using real material. A useful contribution can document a false match, a missing field or a failed replication. A specialist should assess any new textual parallel. Physical joins require separate evidence.

## Join the research

Read the [contributor guide](CONTRIBUTING.md) or give your research assistant this prompt.

> Read AGENTS.md, the protocol, SOURCES.md and LOG.md. Check ongoing work and take one unclaimed starter task. Record the comparison and its failure condition before testing. Reproduce the example, challenge the result and report the limits. Prepare a reviewable change with tests and source references.

[Research log](LOG.md) · [Study form](docs/study-template.md) · [Agent instructions](AGENTS.md)
