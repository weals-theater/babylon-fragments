# BF-22 · Two more correct calls, two fewer distinct lines

**22 December 2026 · Exploratory · [Plan](plan.md) · [Code](../../top_twenty.py)**

With one **global top 20**, both orders returned **20 correct calls**.
Giving two-sided matches priority reduced the number of different
correctly located lines from 12 to 10. With **up to 20 reviews per
work**, correct calls rose from **149 to 151 of 154** (96.8% to 98.1%).
Distinct correct lines fell from **83 to 81**. Several queries can point
to the same editorial line. The two objectives can diverge.

## Same suggestions, different review order

We kept all 996 [BF-21](../two-sided-context/result.md) suggestions,
including 905 correct calls. The baseline ranks by the number of
distinct visible pairs shared on the central line. Priority puts the
242 two-sided confirmations first, keeping the baseline order within
each group. One qualifying top reading has to match both neighbors
in order, with at least one shared pair on each side. Missing context
never removes a suggestion. The budget limits only what is reviewed.

Each arrow goes from score order to priority order. The pool column
gives correct suggestions available out of all suggestions before
review. Rows count different correctly located lines within each work.
A dash marks an empty queue.

| Work | Pool | Reviews | Correct calls | Distinct rows | Two-sided calls reviewed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Creation I | 267/296 | 20 | 20 → 20 | 14 → 10 | 9 → 20 |
| Erra I | 81/91 | 20 | 19 → 20 | 10 → 11 | 8 → 20 |
| Descent of Ištar | 36/38 | 20 | 19 → 20 | 11 → 11 | 5 → 11 |
| Theodicy | 12/14 | 14 | 12 → 12 | 6 → 6 | 2 → 2 |
| Righteous Sufferer I | 188/196 | 20 | 20 → 20 | 10 → 10 | 14 → 20 |
| Counsels of Wisdom | 42/46 | 20 | 20 → 20 | 11 → 11 | 2 → 2 |
| Prayer to Šamaš | 75/89 | 20 | 19 → 19 | 10 → 10 | 0 → 0 |
| Prayer to Nabû | — | 0 | — | — | — |
| Hymn to Gula | 204/226 | 20 | 20 → 20 | 11 → 12 | 3 → 20 |
| Per-work total | 905/996 | 154 | 149 → 151 | 83 → 81 | 43 → 95 |
| Single global queue | 905/996 | 20 | 20 → 20 | 12 → 10 | 7 → 20 |

Erra and Ištar gained one correct call each. The other six active
queues broke even. The mean change was +0.25 correct calls per active
work, meeting the planned prediction with the fixed tie order. The
new lists retained 102 of the 154 original entries. Of 52 displaced
calls, 50 were correct. All 52 entrants were correct. In the global
queue 13 correct calls replaced 13 other correct calls.

No wrong call on this panel had two-sided support. With a common tie
order, promotion can therefore only sustain or improve the number of
correct calls here. This property was already known from BF-21.
A confirmed error on a fresh text could displace a correct call.
Creation I illustrates a different cost even without a confirmed error.
Its top 20 covered four fewer distinct rows.

## What if some answers are missing?

The fixed stress assignment withdrew the answer row for 946 of 1,884
queries and used the present search for the rest. An abstention in the
selected search stayed an abstention. The mixed queue had 477 correct
calls among 699 suggestions. Across 150 reviews, priority replaced
40 correct calls and seven errors with 47 correct calls. Four works
improved, four broke even and the mean gain was +0.875 per active work.

| Work | Mixed reviews | Correct calls | Distinct rows |
| --- | ---: | ---: | ---: |
| Creation I | 20 | 19 → 20 | 15 → 14 |
| Erra I | 20 | 16 → 19 | 10 → 12 |
| Descent of Ištar | 20 | 17 → 17 | 12 → 12 |
| Theodicy | 10 | 6 → 6 | 5 → 5 |
| Righteous Sufferer I | 20 | 18 → 20 | 14 → 14 |
| Counsels of Wisdom | 20 | 17 → 17 | 13 → 13 |
| Prayer to Šamaš | 20 | 15 → 15 | 11 → 11 |
| Prayer to Nabû | 0 | — | — |
| Hymn to Gula | 20 | 19 → 20 | 14 → 15 |
| Per-work total | 150 | 127 → 134 | 94 → 96 |

Reviewed errors from withdrawn rows fell from 16 to 10. Other errors
fell from seven to six. The mix is an artificial stress check. The
frequency of missing answers in live searches is unknown.

With every answer row removed there were 327 false suggestions, 117
reviewed under the per-work cap. Searching only XI, where each target
work was absent, gave 121 false suggestions and 20 reviews in one
reference queue. Neither negative control had any confirmed suggestion,
so promotion left both lists unchanged.

## Sensitivity at rank 20

| Queue | Score order range | Priority range | Score order mean | Priority mean |
| --- | ---: | ---: | ---: | ---: |
| Per work, answer present | 146–150 | 148–151 | 148.35 | 150.36 |
| Global, answer present | 20–20 | 20–20 | 20.00 | 20.00 |
| Per work, mixed | 116–137 | 129–141 | 126.78 | 133.91 |

These are attainable correct counts for each method separately. The
orders share the same opaque IDs, so subtracting opposite endpoints
would ignore their dependence. Seven present queues split a tie under
score order and five did so with priority. With k slots left for a
tied group of c correct and w wrong calls, the group can add between
max(0, k − w) and min(k, c) correct calls. The uniform mean adds
k × c / (c + w). The JSON gives exact fractions.

In Erra, every tie order yields 18 or 19 correct calls before promotion
and 20 after it. In Ištar, both methods can reach 20. The gain in a
second work therefore depends on the tie order. These ranges describe
sorting uncertainty alone. Reused witnesses and labels, shared rows
and few works limit generalization.

## Data, checks and reproduction

We followed the plan using the [pinned panel](../withdrawal-across-works/inputs.json)
and [XI control](../pair-support/plan.md) under the [existing eBL terms](../../SOURCES.md).
The [BF-15 screen](../withdrawal-across-works/result.md) kept 2,607
of 6,618 readings. Of these, 1,884 on 630 rows had outside counterparts.
We reused BF-21's 5,652 searches, whole-provenance split, museum checks,
witness exclusions, literal boundaries and numbered neighbors. A withdrawn
reference cannot supply context. The order uses only central score,
confirmation and the opaque tie ID. The evaluator alone uses editorial
locations to assess correctness. These are previously aligned readings.
Attribution requires specialist review.

A separate pair enumeration using the same literal and line-break
screens reproduced the queue counts, entries, exits, distinct rows,
tie bounds and expectations. We left the matcher unchanged. A useful
next test would compare review budgets on fresh labels while limiting
repeated suggestions for the same candidate row.

Run from the repository root with CPython 3.9 or newer and curl.
The README examples, 182 tests and previous study checks passed on
CPython 3.14.6. Keep downloads outside Git. Stop if snapshot hashes
or register order change.

```sh
set -eu
folder=$(mktemp -d)
base=https://raw.githubusercontent.com/mitchhs12/gilgamesh_ds/bb1cda24d10603e2ab37a88efa6af40701b72a68/data/raw
curl -fsSL --compressed "$base/Standard_Babylonian_XI.json" -o "$folder/XI.json"
python - "$folder" <<'PY'
import json, pathlib, subprocess, sys
folder = pathlib.Path(sys.argv[1])
panel = pathlib.Path("studies/withdrawal-across-works/inputs.json")
for key, meta in json.loads(panel.read_text(encoding="utf-8")).items():
    subprocess.run(["curl", "-fsSL", "--compressed", meta["url"],
                    "-o", str(folder / (key + ".json"))], check=True)
PY
python match.py
python match.py --minimum 3
python match.py review-example.json
python match.py review-example.json --no-review
python -m unittest discover -s tests -v
python top_twenty.py "$folder"
```
