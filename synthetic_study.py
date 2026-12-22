"""Run the finite synthetic BF-01 experiment. No external data or packages."""
import argparse
import json
from collections import Counter
from dataclasses import dataclass
from random import Random

from bf01 import rarity, scores
from match import pairs

METHODS = ("count", "rarity", "ordered", "shuffled")
CONDITIONS = ("intact", "partial", "short", "interrupted", "single", "formula")


@dataclass
class Query:
    lines: list
    target: str  # Empty for a query from a work outside the index.
    condition: str


def passage(tag, kind, formula):
    """Return reference, query and a shape-matched absent-work query."""
    a, b, c, d, e, f, g, h, i = [f"{tag}.{x}" for x in range(9)]
    left, right, extra = f"{a} {b} {c}", f"{d} {e} {f}", f"{g} {h} {i}"
    ref = [left, right]
    if kind == "intact":
        return ref, ref[:], [left, extra]
    if kind == "partial":
        return ref, [left, f"{d} {e} ?"], [left, f"{g} {h} ?"]
    if kind == "short":
        short = [f"{a} {b}", f"{d} {e}"]
        return ref, short, short[::-1]
    if kind == "interrupted":
        interrupted = [left, "", right]
        return interrupted, interrupted[:], [left, "", extra]
    if kind == "single":
        line = [f"{left} {d}"]
        return line, line[:], [f"{left} {g}"]
    if kind == "formula":
        return [formula, right], [formula, f"{d} {e}"], [formula, f"{g} {h}"]
    raise ValueError(kind)


def generate(seed):
    """Each block holds an indexed work and an unindexed companion work."""
    rng, ids = Random(seed), Random(seed + 10000)
    references, queries = {}, {}
    formula = f"{seed}.A {seed}.B {seed}.C"
    for block in range(8):
        work = f"W{block + 1}"
        references[work] = []
        kinds = list(CONDITIONS) + rng.choices(CONDITIONS, k=24)
        for slot, kind in enumerate(kinds):
            ref, positive, absent = passage(f"{seed}.{block}.{slot}", kind, formula)
            references[work].extend(ref)
            if slot == 0:
                # A different work can preserve exactly the same visible text.
                absent = positive[:]
            for lines, target in [(positive, work), (absent, "")]:
                key = f"{ids.getrandbits(64):016x}"
                if key in queries:
                    raise ValueError("Duplicate query ID")
                queries[key] = Query(lines, target, kind)
    return references, queries


def evaluate(seed, trace=False):
    return score_tables(*generate(seed), seed, trace)


def score_tables(references, queries, seed, trace=False):
    original = {work: pairs(lines) for work, lines in references.items()}
    weights = rarity(list(original.values()))
    rng = Random(seed + 20000)
    shuffled = {}
    for work, lines in references.items():
        copy = lines[:]
        rng.shuffle(copy)
        shuffled[work] = pairs(copy)
    tables = {method: {work: {} for work in references} for method in METHODS}
    for key, query in queries.items():
        visible = pairs(query.lines)
        for work, doc in original.items():
            result = scores(visible, doc, weights)
            control = scores(visible, shuffled[work], weights)
            result["shuffled"] = control["ordered"]
            for method in METHODS:
                tables[method][work][key] = result[method]
            if trace:
                print(json.dumps([seed, key, work, result, control]))
    return queries, tables


def absent_scores(queries, table):
    return [max(row[key] for row in table.values())
            for key, query in queries.items() if not query.target]


def calibrate(queries, table):
    negatives = absent_scores(queries, table)
    if not negatives:
        raise ValueError("Calibration requires absent works")
    observed = {s for row in table.values() for s in row.values() if s > 0}
    for cutoff in sorted(observed):
        if 10 * sum(s >= cutoff for s in negatives) <= len(negatives):
            return cutoff
    return float("inf")


def review(row, correct, cutoff, budget=20):
    """Give the selected IDs and tight correctness bounds across boundary ties."""
    eligible = sorted((k for k, s in row.items() if s >= cutoff),
                      key=lambda k: (-row[k], k))
    selected = set(eligible[:budget])
    if len(eligible) <= budget:
        return selected, [len(selected & correct)] * 2
    boundary = row[eligible[budget - 1]]
    fixed = {k for k in eligible if row[k] > boundary}
    tied = {k for k in eligible if row[k] == boundary}
    slots = budget - len(fixed)
    known = len(fixed & correct)
    low = known + max(0, slots - len(tied - correct))
    high = known + min(slots, len(tied & correct))
    return selected, [low, high]


def summarize(queries, table, cutoff):
    works, recovered = {}, set()
    for work, row in table.items():
        correct = {key for key, q in queries.items() if q.target == work}
        chosen, bounds = review(row, correct, cutoff)
        recovered.update(chosen & correct)
        boundary = min((row[k] for k in chosen), default=None)
        tied_outside = sum(row[k] == boundary for k in row.keys() - chosen)
        works[work] = dict(correct=len(chosen & correct), reviewed=len(chosen),
                           recoverable=len(correct), bounds=bounds,
                           tied_outside=tied_outside)
    absent = absent_scores(queries, table)
    totals = {field: sum(work[field] for work in works.values())
              for field in ("correct", "reviewed", "recoverable", "tied_outside")}
    return dict(works=works, totals=totals, absent=sum(s >= cutoff for s in absent),
                total_absent=len(absent),
                by_condition=Counter(queries[k].condition for k in recovered)), recovered


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--evidence", action="store_true",
                        help="Print line evidence as JSON Lines instead of summaries")
    args = parser.parse_args()
    dev, calibration = evaluate(1927, args.evidence)
    cutoffs = {m: calibrate(dev, calibration[m]) for m in METHODS}
    test, evaluation = evaluate(2026, args.evidence)
    if args.evidence:
        return
    report, hits = {}, {}
    for method, cutoff in cutoffs.items():
        result, hits[method] = summarize(test, evaluation[method], cutoff)
        result["cutoff"] = cutoff if cutoff != float("inf") else "abstain"
        result["dev_absent"] = sum(
            s >= cutoff for s in absent_scores(dev, calibration[method]))
        report[method] = result
    for method in METHODS:
        result = report[method]
        result["delta_from_count"] = [
            row["correct"] - report["count"]["works"][w]["correct"]
            for w, row in result["works"].items()]
        deltas = result["delta_from_count"]
        result["mean_delta"] = sum(deltas) / len(deltas)
        result["count_only"] = Counter(
            test[k].condition for k in hits["count"] - hits[method])
        result["method_only"] = Counter(
            test[k].condition for k in hits[method] - hits["count"])
    report["available"] = Counter(q.condition for q in test.values() if q.target)
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
