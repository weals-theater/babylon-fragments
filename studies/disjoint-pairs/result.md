# Two points from three positions in Gilgameš XI

**Keep the baseline unchanged.** In this [planned check](plan.md), requiring
two pairs with no shared positions removed **2 wrong locations at the cost of
19 correct ones**. With every copy of the target row removed, the same check
cut unique wrong suggestions from 18 to 10. Only the second prediction held.

## Where the two points came from

The first rejected wrong location in input order had one winning reading.
The query had three distinct visible pairs and the winner had four. They
shared exactly two. Both came from **one run of three signs**.

| Screened reading | Boundary slots | Starts of the two shared pairs | Span used |
| --- | --- | --- | --- |
| Query | 1, 4, 8, 9, 10 | 5, 6 | 5–7 |
| Wrong row | 1, 5 | 6, 7 | 6–8 |

Positions start at one. A boundary marks a whole excluded item, so these
are positions in the filtered input. Neither pair crossed a gap. The middle
sign contributed to both points. Only one eligible row outside the query
group carried this run, and it was a different display row. The right row
was available but fell below the cutoff. This example does not establish
that the run is a common formula. A real repetition can still mislocate a line.

In a separate **invented** absent-work example, `L ? A B C ? R` and
`M ? A B C ? S` earn two points from `A B` and `B C`. The veto catches that
collision but also rejects a genuine short copy. An unrelated four-sign
run can pass both the veto and a three-point cutoff.

## Comparison

Each query used the same outside pool for every rule. [The script](../../disjoint_pairs.py)
calls [match.rank](../../match.py) with one screened line per reading and
opaque indices. Each row takes its highest individual score. A tie across
rows abstains. At least one top reading on the unique winning row must support
the same two distinct pair types on four separate positions in both readings
to survive the veto. Later occurrences and either order count. No runner-up
is promoted. The absent arm filters out every target reading before choosing
the winner. Each score depends only on its two input lines.

| Target row | Rule | Correct | Wrong | Tied | Below cutoff | Vetoed |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| Present | Baseline ≥2 | 57 | 7 | 8 | 34 | 0 |
| Present | ≥2 plus veto | 38 | 5 | 8 | 34 | 21 |
| Present | Minimum 3 | 34 | 5 | 3 | 64 | 0 |
| Removed | Baseline ≥2 | — | 18 | 6 | 82 | 0 |
| Removed | ≥2 plus veto | — | 10 | 6 | 82 | 8 |
| Removed | Minimum 3 | — | 10 | 0 | 96 | 0 |

Each row totals 106. The veto retained four more correct locations than a
minimum of three at the same observed wrong counts. The planned comparison
with the default cutoff still failed. The table below gives removals out of
the corresponding baseline suggestions for each held-out provenance.

| Provenance | Queries | Correct lost | Wrong removed | Alerts removed with target absent |
| --- | ---: | ---: | ---: | ---: |
| Nineveh | 60 | 11 / 33 | 1 / 2 | 4 / 5 |
| Babylon | 30 | 5 / 17 | 1 / 5 | 3 / 11 |
| Aššur | 12 | 2 / 6 | 0 / 0 | 1 / 2 |
| Kalḫu | 4 | 1 / 1 | 0 / 0 | 0 / 0 |

## Input audit

- The [pinned edition and credits](../../SOURCES.md#disjoint-pairs-in-gilgameš-xi)
  cover 329 display rows. Of 1,122 readings, 3 were quotations. The 14 Library
  witnesses were split by provenance. Museum numbers were distinct and a
  check of complete witness token sequences found no identical copies across
  groups. Known pieces stay together. Unrecorded joins remain possible.
- Before scoring, I checked intact indexed signs, supplied and partial words,
  marked uncertainty, unknowns and a damaged word between intact neighbors.
  Following the [BF-06 screening approach](https://github.com/weals-theater/babylon-fragments/pull/6),
  only literal, unmarked manuscript words contribute. Case and subscripts
  survive. Edition reconstructions, labels, translations and catalogue fields
  never enter the score.
- The plan left ambiguous line structure to the parser check. I excluded
  3 readings with omitted words, 14 spanning breaks or columns and 6 empty
  readings. No lines were concatenated. In the remaining 1,096 readings,
  1,572 words survived. Each of 6,771 rejected words and 409 nonword items
  became a separate `?`.
- 590 readings lacked two distinct pairs. Of 506 eligible readings on 292
  rows, 400 lacked a same-row reference in another group. The remaining 106
  queries covered 42 rows. No cutoff or inclusion rule changed after scoring.

## Reproduce

Run from the repository root with Python 3.9+ and the standard library.
Tested on Windows with CPython 3.11.1. The download goes outside the checkout.
Use `curl` in place of `curl.exe` on Unix. The script checks the [planned
SHA-256](plan.md) before parsing.

```sh
python match.py
python match.py --minimum 3
python -m unittest discover -s tests -v
curl.exe -fL -sS --create-dirs https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw/Standard_Babylonian_XI.json -o ../.codex-tmp/babylon-disjoint/Standard_Babylonian_XI.json
python disjoint_pairs.py ../.codex-tmp/babylon-disjoint/Standard_Babylonian_XI.json
```

The public example returned the two expected scores of 2, then an empty
list at 3. All 13 tests passed with invented or local non-corpus inputs.
The study prints JSON counts, group totals and the first wrong veto's
structure. Missing counter keys mean zero.

## Limits and review

Codex prepared the plan, inspected the parser and ran the study. A second
Codex calculation rebuilt both pools and enumerated matching positions
directly. It reproduced the counts using the same parser output. There has
been no independent replication on fresh material or human philological review.

One query moves a proportion by about 0.94 percentage points. Queries share
witnesses, rows and pools, and only seven baseline mistakes were available
with the target present. These counts describe one edition. The removed-row
test still contains the same work. Whole-work absence was tested only with
invented inputs. A useful next check would use curator-held locations from
other works and remove entire works as controls. Any reading, attribution
or physical join needs separate specialist review.
