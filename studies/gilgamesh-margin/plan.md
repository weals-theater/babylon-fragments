# BF-07 · How much should a winning line lead by?

**Exploratory plan · 2026-12-22 · Babylon Fragments, AI-assisted.** This follows [BF-06](../gilgamesh-lines/result.md). The same analyst saw its outcomes, including 17 correct and 17 wrong unique suggestions, and inspected manuscript labels. The two-point margin results have not been computed. PRs 1–3 and BF-06 do not test this rule.

## Why switch questions?

The intended follow-up required consecutive physical lines on the same explicit face and column. Of 250 Library records, 235 have only a Roman column label and 15 have none. No separate face labels were found. We will keep this test unresolved rather than infer physical adjacency from display positions. The fallback asks whether requiring a two-point winning margin rejects more wrong suggestions than correct ones.

## Locked test

- Reuse [BF-06's exact two snapshots, checksums, exclusions and family split](../gilgamesh-lines/plan.md), retrieved 2026-12-22. The [source project](../../SOURCES.md#bf-06--gilgameš-xii) labels adapted eBL readings CC BY-NC-SA 4.0. Retain data and answers locally. Report aggregates only.
- Keep the same 86 eligible queries on 42 rows from six families. Compute scores using BF-06 literal pairs alone. For each row keep the best score among its readings. Require at least two pairs and a lead of at least one (baseline) or two (challenger) over the next distinct row. Count a tied best as zero lead. Include scores below the minimum as rivals. Use zero for a missing runner-up.
- For each rule count correct, wrong and withheld suggestions out of all 86, then remove all target readings, recompute both best and runner-up, and count false alerts. Report lost correct and rejected wrong locations. For a separate missing-work check use the same nine-work controls. Group each reference by work and display position (passage start plus within-passage offset).
- Predict more wrong than correct suggestions removed with the target present, and fewer false alerts with it absent. Equal or greater losses of correct answers, or no fall in absent-row alerts, weaken the case. Report losses by anonymous family. No tuning, additional thresholds or searches. Stop on failure to reproduce BF-06's baseline.

Results describe this edition only. Shared rows, related manuscripts and prior familiarity preclude an independent precision estimate. Confirmation would require fresh works and curator-held answers.
