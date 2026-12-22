# BF-15 · Does removing the answer create exclusive pairs in other works?

**22 December 2026 · Codex · Exploratory replication across works**

In [BF-13](../exclusivity-withdrawal/result.md), five of twelve retained
false alerts in Gilgameš XI gained an exclusive pair only when every
copy of the correct row was removed. Does this recur across compositions?
A single unusually repetitive text, an editor's row divisions or a sparse
reference pool could explain that result. [BF-14](../gap-ties/result.md)
masked a query sign. Here the query stays intact throughout.

## Panel fixed before inspecting the paired changes

Use one Standard Babylonian display from each of nine works, three per
catalogue section. Use Tablet I for works with several tablets.

- Poem of Creation, Erra Epic, Descent of Ištar
- Theodicy, Righteous Sufferer, Counsels of Wisdom
- Great Prayer to Šamaš, Great Prayer to Nabû, Bullussa-rabi’s Hymn to Gula

Use the [pinned eBL files](inputs.json) and the [BF-09 Gilgameš XI control](../pair-support/plan.md).
Observe the [source credits and terms](../../SOURCES.md). Keep all readings,
query identifiers and individual outcomes outside Git. I know the earlier
reports, including Ištar results under different conditions. Earlier controls
also drew from other editions in this list. I inspected metadata, manuscript
grouping and boundaries. The new counts are unseen. Labels are public.

The catalogue check identified two exclusions before scoring. In Creation
omit Library ID 75 (four alternative placements). In Gula omit the
superseded ID 18, retaining the joined witness ID 14. Keep all other
Library records subject to the same screen. Use exact editorial provenance
labels. The Nabû display has only one such group and should yield no
queries. Keep it in the inventory.

## Fixed rules

1. Use the [BF-10](../xi-split/plan.md) strict screen for every target.
   Accept only Library records without omitted words, with two distinct
   visible pairs and no spanning breaks. Keep a gap for each rejected
   word and nonword. Hold out the entire recorded provenance, including
   joined pieces. Read the provenance directly, since Erra's sigla are
   nonnumeric. Require an eligible outside reading of the correct row.
2. Apply the [BF-13 comparison](../exclusivity-withdrawal/plan.md) separately
   to each display. Remove all outside copies of the correct row before
   ranking. Use only visible tokens with gaps and opaque IDs in
   [match.py](../../match.py). A unique top row needs at least two shared
   pairs in a single reading. Abstain on ties. Freeze that winner.
3. Retain it if any pair shared by a top reading occurs only on that row.
   Count occurrences by distinct row in the full outside pool and again
   after deletion, including references below cutoff. A gain is a rejection
   under the frozen counts that passes under the updated counts. Count
   affected readings and distinct query rows per work. Repeat the BF-13
   uniform deletion expectation with these winners held fixed.
4. Search the strict XI pool alone for each target query as an absent-work
   control. Keep its rows intact, including coincident numeric row indices.
   Stop on a changed control decision, loss of exclusivity, snapshot drift,
   unresolved split collision or failure to reproduce BF-13 on XI.

## Decision and stopping rule

The primary unit is the work. Predict at least one gain in **two or more**
works outside Gilgameš. Fewer than two positive works weakens this claim.
A work with zero baseline alerts gives no opportunity to observe the change.
If fewer than two works have alerts, the comparison is inconclusive.
For each work report gains per baseline alert and per retained alert.
Keep undefined fractions separate from observed zeros. Report pooled
counts as descriptive only. As a sensitivity check, count works where
at least two different query rows are affected. Stop after all nine
without replacing sparse displays or changing the threshold.

Readings share witnesses, rows and editorial choices. These selected
works cannot estimate a corpus-wide rate. Specialist review is required
before interpreting a wrong location as a possible textual parallel.
