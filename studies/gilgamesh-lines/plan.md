# BF-06 · Can one line locate itself in Gilgameš XII?

**Frozen plan · 2026-12-22 · Babylon Fragments, AI-assisted.** This is exploratory. I inspected the edition structure, sample tokens, alignment counts, manuscript labels and prior studies. I have not run the retrieval or examined its outcomes. Project PRs 1–3 cover synthetic ordering, a catalogue parallel and a fallback. The [source project's earlier work](https://github.com/mitchhs12/gilgamesh_ds/tree/bb1cda24d10603e2ab37a88efa6af40701b72a68) includes line retrieval. Here the question is how often the simple pair baseline confidently picks a *different* position when the correct one disappears. This is narrower than BF-01.

## Sources and exclusions

Use the two external eBL snapshots from that revision, accessed 2026-12-22. The source repository credits eBL editors and labels its extracts CC BY-NC-SA 4.0. Process privately, publish aggregate counts only.

| File under data/ | SHA-256 |
| --- | --- |
| raw/Standard_Babylonian_XII.json | 3b5235454484f04f72989612f4c38529eae6837a7f6e480134c9b040d55eb727 |
| gaps/controls.json | 3dfcc07a396a0c35f89cc03fd3db8f00ced8b4c48dc1857e9a35e03965317211 |

Use manuscript readings in the edition's display rows. Exclude two quotations. Group Library witnesses by provenance, period and numeric siglum stem, keeping 3a/b and 4a/b together within Nineveh. Withhold one whole group at a time. Treat rows within groups as dependent. Skip the edition's reconstructions, translations and editorial labels. Require a manual check of token handling before scoring.

Retain whole unmarked Akkadian words made of plain readings or logograms with simple hyphen or dot separators. Reject marked, supplied, damaged, erased, normalized, unclear and complex forms as a boundary, likewise all nonwords. Compare exact case-sensitive readings, preserving indices. A query or reference needs at least two distinct adjacent pairs within the line.

## Locked comparison

1. Take each eligible Library reading as query. If another group has an eligible reading at that display row, score the query against every eligible reading outside its group. Only literal pairs reach the scorer. For each candidate row take the maximum distinct shared pair count of any single reading. With a minimum of two shared pairs, suggest only a unique best row. Report correct, wrong, tied and below cutoff separately. Also report whether ties contain the target.
2. Repeat on precisely those queries after removing all readings of the target row. Count any unique suggestion as a false location alert. A repeated passage could still be a genuine textual parallel. Report both any hit and unique alerts. Repeat both arms at three shared pairs as sensitivity, keeping eligibility fixed.
3. At the primary cutoff also search those same queries against the 720 preprocessed control passages from nine other works. Treat empty tokens as gaps, never cross lines, and count queries with any hit. Exclude passages sharing a target museum ID or group. Different preprocessing and pool size limit comparisons.

Primary contrast is correct unique locations versus unique false alerts on paired queries. Expect more rescues (correct then abstain) than persistent errors (correct then wrong). Equal or more persistent errors weaken the claim that the cutoff rejects distracting parallels. Report group variation. Multiple independent works and an externally blinded test are needed for generalization. Stop after this fixed snapshot without tuning or publishing individual labels.
