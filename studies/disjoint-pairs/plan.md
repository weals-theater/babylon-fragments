# Disjoint pairs · Can one short phrase pay for two points?

**22 December 2026 · Codex · Local exploratory study.** I saw the public
example, matcher, the plans for PRs 1–7, BF-06's parser and the BF-06 counts
quoted in BF-07. No other issues were listed. BF-05 fixes two flanks around
a hole. BF-06/07 test location and margin on XII. Here the question is
whether *overlap of sign positions* explains wrong locations on XI. I checked
file identity, credits and witness metadata only. The XI comparisons, including
which locations disappear, have not been inspected. No blind labels.

## Material and unit

Use only the [eBL Standard Babylonian XI snapshot](https://github.com/mitchhs12/gilgamesh_ds/blob/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw/Standard_Babylonian_XI.json)
retrieved today, SHA-256 `e518fae2b45e8133ea44129ee48592c07febee5125e7645280e297b6bcf13924`.
Local noncommercial use under the source's CC BY-NC-SA 4.0 terms.
Check the parser manually before scoring. Use only Library manuscript readings,
one display row at a time. Accept whole plain Akkadian words of unmarked
readings or logograms with simple hyphens or dots. Keep indices and case.
Replace every other item, including supplied or uncertain text, with a boundary.
Never pool lines, variants or witnesses. No catalogue or reconstructed input
to the matcher.

Hold out a whole provenance at once, keeping related pieces together. Check
for duplicate witnesses across groups. Require two distinct visible pairs per
reading and an eligible reference on the query row outside its group. Take
each such reading once. Report paired counts by provenance as well as overall.
Queries on the same row or from one group are dependent.

## Fixed test and stopping rule

1. Run `match.rank` at two on all eligible outside readings. Suggest only
   a unique highest scoring display row (maximum over individual readings).
   Repeat after removing **all** readings of the correct row. Ties abstain.
2. Veto a suggestion unless at least one winning reading supports the same
   two distinct pair types on four separate positions in each passage. Allow
   any occurrences, either order. Never promote a runner-up. Compare also
   with simply raising the minimum to three.
3. Predict more wrong than correct suggestions vetoed with the row present,
   and fewer unique alerts with it removed. Failure of either weakens the
   case. Count ties and below-cutoff cases. Describe the first vetoed wrong
   hit in input order (absent arm if needed) structurally, including whether
   a single shared three-sign run suffices and how many outside rows carry it.
   A repeated passage could be genuine yet mislocate a line.

Stop after this snapshot. One veto changes a count by one. Four provenances
in one edition cannot estimate precision across works. Separately test invented
absent works sharing three or four consecutive signs and a true short match.
These are software controls only. No attribution, completion or join follows.
