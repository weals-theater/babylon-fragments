# BF-24 · Does the batch search cover more correct lines in new works?

**23 December 2026 · Codex · Transfer check**

[BF-23](../row-diversity/result.md) covered 28 more known rows at
151/154 correct calls. The gains came from just three works. A sparse
edition may have too few confirmed suggestions to change a top 20.
A false confirmation could displace a correct repeat. Test the rule
as the default order in batch search, keeping single queries unchanged.

## Inputs fixed before scoring

I know the earlier results. I inspected the catalogue, display metadata,
overlaps, editorial notes and token handling, including examples of
damaged and plain words. The new retrieval outcomes are unseen. These
are public alignments, without independent blinding.

Use the [13 pinned eBL displays](inputs.json) in register order. Follow
the [source terms](../../SOURCES.md) for local noncommercial comparison.
The first ten are new target compositions. Select DOI-flagged works
from literary sections 1–3 with at least 80 catalogue verses and a
single Standard Babylonian chapter, excluding earlier targets and
BF-06 controls. Add Maqlû I to test another genre. Keep even the
single-provenance displays. Separately test Tablet II of Creation,
Erra and Righteous Sufferer, whose first tablets were in BF-23.
Do not pool these strata or replace sparse works.

Omit earlier museum records in Elevation (2, 5), Creation II (1),
Erra II (11, 12) and Righteous Sufferer II (1). Exclude uncertain
provenance in Adapa (1) and Righteous Sufferer II (2), a questioned
identification in Address (53) and alternative placements in Creation
II (37). Apply exclusions to centers and context. Hold out whole
recorded provenances, including potential joins. Check Library museum
stems across the panel and [Gilgameš XI](../pair-support/plan.md).
Keep readings, individual predictions and keys outside Git.

## Locked comparison

1. Use the [BF-21 screen](../two-sided-context/plan.md). Exclude
   omissions, spanning lines and non-Library records. Mark rejected
   words as gaps. Require two visible pair types per center and an
   outside center at the query row. Keep one-pair neighbors. No
   restorations, metadata or true query locations enter ranking.
2. Number **all** centers consecutively from zero across the register,
   using [BF-22 IDs and masks](../top-twenty/plan.md). Use the same
   searches with and without diversity. A unique top row needs two
   shared pairs and one exclusive pair on a top reading. Confirm only
   when a qualifying copy matches both immediately adjacent numbered
   lines in order. Sort confirmed first, then by descending score
   and ascending opaque ID. Within confirmed calls, place the first
   occurrence of each predicted work and row before repeats, stably.
   Preserve every suggestion and the entire unconfirmed suffix.
3. Compare up to 20 per work with the answer present. Count correct
   calls per review and distinct correctly located editorial rows,
   gains and losses by work. Check a single global top 20 per stratum,
   the fixed mixed mask, complete withdrawal of the answer row
   including context, and XI alone as the missing-work control.
   Repeat present, mixed and global comparisons with the same 100
   paired tie orders as [BF-23](../row-diversity/plan.md).
4. Predict at least ten additional correct rows in the new-work
   per-work comparison, gains in at least two works and no decrease
   in total correct calls at equal review counts. Report any local
   losses. Missing a condition weakens the prediction. Fewer than
   two new works with more than 20 confirmed calls leaves replication
   across works inconclusive. Secondary results cannot rescue it.

Stop on snapshot or split drift, a changed candidate set or failure
to reproduce the BF-23 order, otherwise after these comparisons.
Treat works as units and calls within them as dependent. No change
to the rule based on results. Leave interpretation to specialists.
