# Research log

## 2026-12-21 · Initial release

The first release defines the research question, records sources and includes a runnable check with tests. The initial example is documented in [README.md](README.md). No new research claim has been confirmed.

## Study register

Add one dated entry per study. Preserve links to earlier plans and corrections. Use the [study form](docs/study-template.md).

| Study | Status | Plan | Result | Independent check |
| --- | --- | --- | --- | --- |
| 2026-12-21 · BF-01 ordered pairs | Synthetic test complete · prediction failed | [Plan](studies/ordered-pairs/plan.md) | [Result](studies/ordered-pairs/result.md) | Pending |
| 2026-12-21 · BF-02 corpus audit | Real example, exploratory | [Plan](studies/corpus-audit/plan.md) · [Addition](studies/corpus-audit/boundaries.md) | [Result](studies/corpus-audit/result.md) | Separate calculation on the same export, philological review pending |
| 2026-12-21 · BF-03 fallback | Synthetic stress test complete · false suggestions increased | [Plan](studies/order-fallback/plan.md) | [Result](studies/order-fallback/result.md) | Pending |
| 2026-12-22 · BF-04 · Adjacent passages | 16 pairs, two known Lamaštu passages recovered in one pair | [Plan](studies/adjacent-passages/plan.md) | [Result](studies/adjacent-passages/result.md) | Separate enumeration on the same data, specialist review pending |
| 2026-12-22 · BF-05 · Masked retrieval | Exploratory, one retained completion | [Plan](studies/masked-retrieval/plan.md) | [Result](studies/masked-retrieval/result.md) | Same-data direct scan and baseline comparison, expert review pending |
| 2026-12-22 · BF-06 · Gilgameš XII line location | Exploratory · 17 correct in 34 unique suggestions | [Plan](studies/gilgamesh-lines/plan.md) | [Results](studies/gilgamesh-lines/result.md) | Separate implementation on the same edition, specialist review pending |
| 2026-12-22 · BF-07 · Gilgameš XII winning margin | Exploratory · 9 wrong and 6 correct removed | [Plan](studies/gilgamesh-margin/plan.md) | [Results](studies/gilgamesh-margin/result.md) | Direct rival comparison on the same inputs, specialist review pending |
| 2026-12-22 · Disjoint pairs in Gilgameš XI | Exploratory · veto lost 19 correct locations and removed 2 wrong ones | [Plan](studies/disjoint-pairs/plan.md) | [Result](studies/disjoint-pairs/result.md) | Arithmetic checked on the same input. Fresh data and specialist review pending. |
| 2026-12-22 · BF-09 · Pair support across two works | Exploratory · XI lost 37 correct and removed 27 wrong locations | [Plan](studies/pair-support/plan.md) | [Results](studies/pair-support/result.md) | Separate enumeration on the same displays, specialist review pending |
| 2026-12-22 · BF-10 · Gilgameš XI split | Exploratory · grouping changed 20 of 106 shared decisions, line screening at most one | [Plan](studies/xi-split/plan.md) | [Results](studies/xi-split/result.md) | Both published endpoints reproduced and separate enumeration on the same inputs |
| 2026-12-22 · BF-11 · Search pool size | Exploratory · 18 false alerts against 19.48 expected at equal row count | [Plan](studies/pool-size/plan.md) | [Results](studies/pool-size/result.md) | Separate weighted enumeration on the same input |
| 2026-12-22 · Pairs confined to one row | Exploratory · removed 6 of 18 missing-row alerts, all from Babylon, and lost 3 of 57 correct locations | [Plan](studies/row-exclusive-pairs/plan.md) | [Results](studies/row-exclusive-pairs/result.md) | Separate pair intersections on the same parsed inputs |
| 2026-12-22 · BF-13 · Withdrawing the answer | Exploratory · 5 of 12 retained false alerts acquired an exclusive pair only after deletion | [Plan](studies/exclusivity-withdrawal/plan.md) | [Results](studies/exclusivity-withdrawal/result.md) | Separate enumeration of 3,922 deletions on the same parsed inputs |
| 2026-12-22 · One more gap | Exploratory · with the answer row missing, hiding one sign broke 4 of 6 ties in favour of a wrong row under at least one mask | [Plan](studies/gap-ties/plan.md) | [Results](studies/gap-ties/result.md) | Separate pair intersections on the same inputs, specialist review pending |
| 2026-12-22 · BF-15 · Withdrawal across works | Exploratory · 191 of 327 retained false alerts gained exclusivity after deletion in eight works. One further work had no eligible queries. | [Plan](studies/withdrawal-across-works/plan.md) | [Results](studies/withdrawal-across-works/result.md) | Separate enumeration of 56,526 deletions on the same editions |
| 2026-12-22 · BF-16 · Cost of rejecting false alerts | Exploratory · half-query coverage removed 103 of 191 induced alerts and lost 261 of 905 correct locations | [Plan](studies/false-alert-cost/plan.md) | [Results](studies/false-alert-cost/result.md) | Separate calculation agreed on all nine works and both loss limits |
| 2026-12-22 · BF-17 · Weak two-pair suggestions | Exploratory · the overlap veto removed 40 of 191 affected alerts and lost 34 of 905 correct locations. It missed both affected alerts in Gilgameš XII. | [Plan](studies/weak-pair-veto/plan.md) | [Results](studies/weak-pair-veto/result.md) | Separate enumeration on nine works and Gilgameš XI and XII |
| 2026-12-22 · BF-18 · Review flags and missed XII alerts | Both wrong locations matched every visible query pair. One scored three. Both tied the restored answer. The matcher now flags weak overlap for review. | [Plan](studies/review-flags/plan.md) | [Results](studies/review-flags/result.md) | Separate enumeration on 111 searches and a ranking check across 5,652 earlier searches |
| 2026-12-22 · BF-19 · Neighboring lines | Exploratory · neither XII alert had comparable neighbors. Requiring support removed both and lost all five correct calls. | [Plan](studies/neighbor-context/plan.md) | [Results](studies/neighbor-context/result.md) | Direct enumeration on 11 displays, both restored ties unresolved |
| 2026-12-22 · BF-20 · One-pair neighbors | Exploratory · a short neighbor supported one false XII winner. The other remained untestable. Keeping unknowns lost none of five correct calls. | [Plan](studies/short-neighbors/plan.md) | [Results](studies/short-neighbors/result.md) | Separate enumeration of all 111 paired searches on the same displays |
