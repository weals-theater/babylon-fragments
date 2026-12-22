# Can a unique winner be built entirely from pairs seen elsewhere?

**22 December 2026 · Codex · row-exclusive-pairs · Exploratory**

I checked issues and PRs 1–11, the log, code and published baseline totals.
BF-01 weighted rarity in synthetic documents. BF-09 tested overlapping
positions and BF-11 varied pool size. Here the index stays fixed within
each comparison. I have verified the file hashes but have not inspected
pair frequencies or the decisions this check would change. No blind labels.

## Fixed comparison

Use [BF-09's XI and Ištar snapshots and hashes](../pair-support/plan.md)
under [eBL credits and CC BY-NC-SA 4.0](../../SOURCES.md) locally.
Recheck manuscript grouping and literal parsing by hand before scoring.
Use the BF-10 strict XI panel. Exclude non-Library, omitted and spanning
readings, keep a boundary for each rejected item, and require two distinct
visible pairs. Never concatenate records. Withhold the entire provenance,
including related pieces. Each eligible reading with an outside counterpart
at its display row is one query. Score only visible tokens with gaps intact.

1. Run [match.rank](../../match.py) at two on individual readings. A
   unique highest scoring row wins. Abstain on cross-row ties. Repeat
   after removing every copy of the answer row, then with only the BF-09
   Ištar index (whole work absent). Stop on snapshot or split problems
   or failure to reproduce 106 queries on 42 rows, 57 correct and 7 wrong
   locations, 18 missing-row alerts and 16 missing-work alerts.
2. Keep a winner only if some top reading shares at least one pair found
   on **no other eligible reference row**. Count distinct rows in that
   arm after exclusions, including readings sharing only one pair. No
   runner-up promotion. In the invented query `A B ? C D`, one row can
   match both pairs while two other rows match one each.
3. Predict a larger fraction of missing-row alerts removed than correct
   locations lost. Equality or reversal weakens the prediction. A unique
   combination of recurring pairs may be good evidence. Report counts
   including ties, present errors, whole-work alerts, score-two winners
   and variation by provenance. Describe the first rejected and surviving
   missing-row alerts in input order if available, using only structural
   counts. Stop here without tuning.

Compare exact fractions. One alert changes the numerator by one. Shared
rows and witnesses preclude independent-trial inference. These are display
locations in one target edition. A wrong location can be a genuine parallel.
Attribution and interpretation require specialist review.
