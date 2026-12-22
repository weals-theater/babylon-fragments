"""BF-03. Test one fixed fallback against shifts in absent-work overlap."""
import json
from collections import Counter
from random import Random

from match import pairs
from synthetic_study import (CONDITIONS, Query, absent_scores, calibrate,
                             passage, score_tables, summarize)

SETTINGS = ((0, 0), (1, 1), (5, 1), (1, 5), (5, 5))


def challenge(tag, kind, formula, hard):
    ref, positive, absent = passage(tag, kind, formula)
    if kind == "single":
        # An isolated sign changes the text without changing the visible pairs.
        run = positive[0] if hard else absent[0]
        positive = [f"{positive[0]} ? {tag}.X"]
        ref = positive[:]
        absent = [f"{run} ? {tag}.Y"]
    if kind == "formula":
        positive = ref[:]
        next_pair = positive[1].split()[:2] if hard else absent[1].split()
        absent = [formula, " ".join(next_pair + [f"{tag}.Y"])]
    return ref, positive, absent


def generate(seed, singles, formulas):
    rng, ids = Random(seed), Random(seed + 10000)
    refs, queries = {}, {}
    formula = f"{seed}.A {seed}.B {seed}.C"
    fixed = ["intact", "partial", "short", "interrupted"]
    fixed += ["single"] * 5 + ["formula"] * 5
    for block in range(8):
        work = f"W{block + 1}"
        refs[work] = []
        left = Counter(single=singles, formula=formulas)
        for slot, kind in enumerate(fixed + rng.choices(CONDITIONS, k=16)):
            hard = left[kind] > 0
            left[kind] -= 1
            ref, positive, absent = challenge(f"{seed}.{block}.{slot}", kind, formula, hard)
            refs[work].extend(ref)
            if slot == 0:
                absent = positive[:]
            for lines, target in ((positive, work), (absent, "")):
                key = f"{ids.getrandbits(64):016x}"
                if key in queries:
                    raise ValueError("Duplicate query ID")
                queries[key] = Query(lines, target, kind)
    return refs, queries


def needs_fallback(lines):
    visible = {n for numbers in pairs(lines).values() for n in numbers}
    return not any(n + 1 in visible for n in visible)


def hybrid_score(fallback, ordered, count, rarity):
    if not fallback:
        return ordered
    return round(rarity / 2, 12) if count >= 3 else 0


def evaluate(seed, setting):
    refs, queries = generate(seed, *setting)
    route = {k: needs_fallback(q.lines) for k, q in queries.items()}
    _, scores = score_tables(refs, queries, seed)
    hybrid = {}
    for work, ordered in scores["ordered"].items():
        hybrid[work] = {
            key: hybrid_score(route[key], ordered[key], scores["count"][work][key],
                              scores["rarity"][work][key])
            for key in queries
        }
    scores["hybrid"] = hybrid
    return queries, scores


def compare(queries, tables, cutoffs):
    rows = {}
    for method, table in tables.items():
        row, _ = summarize(queries, table, cutoffs[method])
        works = list(row["works"].values())
        row["bounds"] = [sum(w["bounds"][i] for w in works) for i in (0, 1)]
        row["absent_by_condition"] = Counter(
            q.condition for key, q in queries.items()
            if not q.target and any(r[key] >= cutoffs[method] for r in table.values()))
        rows[method] = row
    for method in ("ordered", "count"):
        delta = [w["correct"] - rows[method]["works"][work]["correct"]
                 for work, w in rows["hybrid"]["works"].items()]
        rows["hybrid"][f"minus_{method}"] = delta
        rows["hybrid"][f"mean_minus_{method}"] = sum(delta) / len(delta)
    return rows


def main():
    dev, calibration = evaluate(3101, (1, 1))
    cuts = {m: calibrate(dev, table) for m, table in calibration.items()}
    report = {"development": {
        m: dict(cutoff=cut if cut != float("inf") else "abstain",
                absent=sum(s >= cut for s in absent_scores(dev, calibration[m])))
        for m, cut in cuts.items()}}
    for single, formula in SETTINGS:
        queries, tables = evaluate(3102, (single, formula))
        report[f"{single},{formula}"] = compare(queries, tables, cuts)
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
