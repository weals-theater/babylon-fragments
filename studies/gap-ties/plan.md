# Can one more gap turn a tie into a wrong suggestion?

**22 December 2026 · Codex · gap-ties · Exploratory**

I checked the log, issues and PRs 1–12. [BF-05](../masked-retrieval/plan.md)
tested completions with a fixed gap. [BF-12](../row-exclusive-pairs/plan.md)
tested pair frequencies. Here the reference readings stay fixed and only
query damage changes. I know the published baselines and checked the file
hashes. I have not inspected the outcomes of these masks. No blind labels.

Use the [BF-09 XI and Ištar files and hashes](../pair-support/plan.md)
locally under the [eBL credits and CC BY-NC-SA 4.0 terms](../../SOURCES.md).
Check grouping and literal parsing by hand first. Repeat BF-12's strict XI
split by entire provenance, keeping related pieces together. Use Library
readings without omissions, excluding spanning XI readings. Preserve every
rejected word and nonword as a boundary. Require two distinct visible pairs
and an outside counterpart on the query row. No restorations or metadata
in scoring. Stop on snapshot or split problems or failure to reproduce
106 queries on 42 rows, 57 correct and 7 wrong, 18 missing-row alerts and
16 missing-work alerts.

1. Use [match.rank](../../match.py) at two pairs on individual readings.
   Take the maximum per display row and abstain on cross-row ties. Compare
   the original with **every** single replacement of a visible query sign
   between two visible neighbours by `?`. Never close a gap, drop a short
   masked query or pool readings. Invented example: `A B C D E` against
   `A B C` and `C D E`. Removing support for one rival can leave the other.
2. **Primary**: remove every copy of the answer row. Predict at least one
   originally tied query gives a unique alert under some mask. Zero such
   queries refutes this on the panel. Damage might only suppress hits.
   Count susceptible readings among maskable ties and distinct affected
   rows. Report mask-level transitions, including alerts lost, and a
   sensitivity check using just the lower middle eligible position per query.
3. Repeat with the answer present and with only BF-09 Ištar references
   (work absent). Separate right and wrong winners. Report the first
   tie-to-wrong case per condition in input then position order if available,
   using only structural counts. Stop without tuning. One case establishes
   possibility only. Masks share readings, rows and witnesses. Interpretation
   of any textual parallel requires a specialist.
