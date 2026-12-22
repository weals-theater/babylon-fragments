# BF-19 · Can neighboring lines reject the two Gilgameš XII alerts?

**22 December 2026 · Codex · Exploratory**

[BF-18](../review-flags/result.md) found two false winners when the answer
was removed. Both matched every query pair and tied when it returned.
I know the earlier results and inspected numbering formats. I have not
scored the neighbors. I predict that comparable neighbors will reject
both false winners and lose at most one of the five correct XII winners.
Either miss or a larger loss weakens this prediction. Damage or different
line divisions could make confirmation rare even at correct locations.

## Freeze the comparison

Reuse the [BF-17 panels](../weak-pair-veto/plan.md), [pinned displays](../withdrawal-across-works/inputs.json)
and [BF-09 snapshots](../pair-support/plan.md) under the [existing terms](../../SOURCES.md).
Keep strict Library readings, exclusions, gaps, provenance groups including
joins, museum checks and outside counterparts. Use the same 219 Ištar
control readings for XI and XII and strict XI for the nine other works.
Keep the answer present, remove its entire row, then search only the
absent-work pool. Fix the original exclusive winners from match.py.
Score context only for individual top readings supplying an exclusive
pair. No change to the matcher. Only the evaluator knows the answer and
can identify which alerts acquired exclusivity on deletion.

1. Use **manuscript numbering**, without inferring physical adjacency
   from editorial row order. Within each manuscript accept identical
   single labels o, r or i through vi, equal prime status and consecutive
   plain positive integers. Reserve all addresses before filtering.
   Block duplicate, modified or range-covered numbers. Disable that
   manuscript label for missing numbers or ranges crossing prime series
   or running backwards. Exclude either endpoint with non-note paratext,
   spanning text or an ineligible reading. Never skip a gap, cross
   witnesses, use a withdrawn reference as context or require labels
   to match across witnesses.
2. Compare previous with previous and next with next. One direction
   with at least two distinct matching literal pairs supports the winner.
   Never pool directions or copies. Reject only if **every** qualifying
   reading has at least one comparable direction and none has support.
   Otherwise keep it, separating untestable from supported. Count the
   extra cost of requiring support even when context is unavailable.
   Check a one-pair threshold on the same eligible lines and reverse the
   directions as a control. No tuning.
3. Describe each XII miss anonymously, including available directions
   and shared counts. With the answer restored, compare the tied top
   readings without requiring exclusivity. Call a tie resolved only if
   one row is supported and the other fails with comparable text.
   Never give a missing neighbor a score of zero.

Count removed suggestions per query for correct and wrong present calls,
all missing-row alerts, the induced subset and absent-work alerts.
Report XII separately from XI and the nine-work panel. Show variation
by work. Stop on snapshot or split drift or a failure to recover the
BF-17 totals. Stop after these comparisons. Five correct calls and two
alerts give little precision. Rows, witnesses and works recur. Keep
texts and answer keys local. Specialist review remains necessary.
