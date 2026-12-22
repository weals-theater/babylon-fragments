"""BF-11. Exact missing-row alerts under uniform thinning of the index."""
import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import json
from math import comb
from pathlib import Path

import match
from pair_support import DIGESTS, check_split, choose, disjoint
from tablet_readings import prepare, read_snapshot
from xi_split import collect


def score_pool(query, pool):
    """Return one (row, score, support) per reading, including non-hits."""
    lines = {i: [" ".join(r.tokens)] for i, r in enumerate(pool)}
    hits = match.rank([" ".join(query)], lines, minimum=2)
    scores = {h["id"]: h["score"] for h in hits}
    return [(r.row, scores.get(i, 0), i in scores and disjoint(query, r.tokens))
            for i, r in enumerate(pool)]


def row_maxima(items):
    """Keep support only if a reading at the maximum score supplies it."""
    best = {}
    for row, score, supported in items:
        best[row] = max(best.get(row, (0, False)), (score, supported))
    return [(row, *value) for row, value in best.items()]


def expectations(items, k):
    """Exact chances of a unique row before and after the support check.

    At each possible winning score choose from lower scores and one row
    at this score. Subtract subsets containing no qualifying reading at
    the winning score. For the filter, only supported winners qualify.
    """
    n = len(items)
    if not 0 <= k <= n:
        raise ValueError("Subset size outside the candidate pool")
    groups = defaultdict(Counter)
    supported = Counter()
    lower = 0
    for row, score, support in items:
        if score < 2:
            lower += 1
        else:
            groups[score][row] += 1
            supported[score, row] += support

    raw = kept = 0
    for score, rows in sorted(groups.items()):
        for row, count in rows.items():
            all_choices = comb(lower + count, k)
            raw += all_choices - comb(lower, k)
            kept += all_choices - comb(lower + count - supported[score, row], k)
        lower += sum(rows.values())
    total = comb(n, k)
    return Fraction(raw, total), Fraction(kept, total)


def outside(query, pool, provenance):
    """Exclude the whole related group and every reading of the target row."""
    def group(r):
        return r.family[0] if provenance else r.family

    return [r for r in pool if group(r) != group(query) and r.row != query.row]


def compare(query, readings, controls):
    family = outside(query, readings, False)
    origin = outside(query, readings, True)
    tokens = query.tokens
    full = choose(tokens, [(r.row, r.tokens) for r in family])
    observed = choose(tokens, [(r.row, r.tokens) for r in origin])
    other = choose(tokens, controls)
    items = score_pool(tokens, family)
    rows = row_maxima(items)
    initial = (int(full.row is not None), int(full.supported))
    for pool in (items, rows):
        if expectations(pool, len(pool)) != initial:
            raise ValueError("Full-pool count disagrees with match.rank")

    counts = Counter(n=1, family=initial[0], family_kept=initial[1],
                     provenance=int(observed.row is not None),
                     provenance_kept=int(observed.supported),
                     other_work=int(other.row is not None), other_kept=int(other.supported))
    counts["gained"] = int(full.row is None and observed.row is not None)
    counts["lost"] = int(full.row is not None and observed.row is None)
    for key, pool, k in (("rows", rows, len({r.row for r in origin})),
                         ("readings", items, len(origin))):
        raw, kept = expectations(pool, k)
        counts[key] = raw
        counts[key + "_kept"] = kept
        counts[key + "_gained"] = raw if full.row is None else 0
        counts[key + "_lost"] = 1 - raw if full.row is not None else 0
    return counts


def check_baselines(total, row_count):
    fields = ("n", "family", "family_kept", "provenance", "provenance_kept",
              "other_work", "other_kept")
    if row_count != 42 or tuple(total[k] for k in fields) != (106, 24, 14, 18, 10, 16, 6):
        raise ValueError("BF-10 panel or controls failed to reproduce")


def run(folder):
    xi, ishtar = [read_snapshot(folder / (name + ".json"), DIGESTS[name])
                  for name in ("XI", "ishtar")]
    check_split([xi, ishtar])
    data, audit = collect(xi)
    strict = [r for r in data if not r.spanning]
    refs, _ = prepare(ishtar, keep_tokens=True, skip_omitted=True)
    controls = [(row, tokens) for _, row, tokens in refs]
    origins = defaultdict(set)
    for r in strict:
        origins[r.row].add(r.family[0])
    queries = [r for r in strict if len(origins[r.row]) > 1]
    total = Counter()
    groups = defaultdict(Counter)
    for q in queries:
        counts = compare(q, strict, controls)
        groups[q.family[0]].update(counts)
        total.update(counts)
    tested = len({q.row for q in queries})
    check_baselines(total, tested)
    directions = {}
    for unit in ("rows", "readings"):
        for suffix in ("", "_kept"):
            directions[unit + suffix] = total["provenance" + suffix] < total[unit + suffix]
    return dict(eligible=len(strict), query_rows=tested, control_readings=len(refs),
                audit=audit, totals=total, provenance_below_expectation=directions,
                by_provenance=dict(groups))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with XI.json and ishtar.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2, ensure_ascii=False,
                     default=lambda f: round(float(f), 6)))
