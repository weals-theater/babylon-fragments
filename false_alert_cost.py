"""BF-16. Compare retrieval-only vetoes on the same queries with and without the answer."""
import argparse
from collections import Counter
from dataclasses import dataclass
import json
from pathlib import Path
from typing import Optional

import match
from pair_support import positions
from tablet_readings import features
from withdrawal_across_works import load_panel

# Order is also the final tie-breaker in leave-one-work-out selection.
RULES = ("exclusive", "half_query", "third_query", "half_either", "three_or_half",
         "three", "lead_two", "two_exclusive", "separate")
FIELDS = ("correct", "wrong", "missing_row", "induced", "stable", "missing_work",
          "correct_on_induced", "spared")

# Published BF-15 counts for queries, raw missing-row alerts, kept, induced,
# raw missing-work alerts and kept. These guard evaluation, never ranking.
EXPECTED = {
    "creation": (593, 109, 73, 39, 37, 28),
    "erra": (174, 37, 35, 18, 29, 21),
    "ishtar": (66, 7, 6, 3, 7, 2),
    "theodicy": (29, 4, 4, 2, 2, 2),
    "ludlul": (293, 75, 71, 54, 31, 18),
    "counsels": (149, 9, 7, 3, 15, 12),
    "shamash": (198, 45, 39, 17, 22, 14),
    "nabu": (0, 0, 0, 0, 0, 0),
    "gula": (382, 114, 92, 55, 46, 24),
}


@dataclass(frozen=True)
class Decision:
    row: Optional[int] = None
    passed: frozenset = frozenset()
    exclusive: frozenset = frozenset()


def separate(left, right, exclusive):
    """The same two distinct types must have disjoint occurrences on each side."""
    for a in exclusive:
        for b in (left.keys() & right.keys()) - {a}:
            if all(any(abs(i - j) >= 2 for i in side[a] for j in side[b])
                   for side in (left, right)):
                return True
    return False


def decide(query, pool):
    """Use only currently searchable readings. No target row is supplied."""
    candidates = {i: [" ".join(t)] for i, (_, t) in enumerate(pool)}
    # A one-pair rival affects both exclusivity and the winning margin.
    hits = match.rank([" ".join(query)], candidates, minimum=1)
    if not hits or hits[0]["score"] < 2:
        return Decision()
    score = hits[0]["score"]
    best = [hit["id"] for hit in hits if hit["score"] == score]
    rows = {pool[i][0] for i in best}
    if len(rows) != 1:
        return Decision()
    winner, = rows
    rivals = set()
    runner = 0
    for hit in hits:
        if pool[hit["id"]][0] != winner:
            runner = max(runner, hit["score"])
            rivals.update(tuple(e["pair"]) for e in hit["evidence"])

    left = positions(query)
    half = 2 * score >= len(left)
    passed, exclusive = {"raw"}, set()
    for i in best:
        right = positions(pool[i][1])
        unique = (left.keys() & right.keys()) - rivals
        if not unique:
            continue
        exclusive.update(unique)
        tests = dict(exclusive=True, half_query=half, third_query=3 * score >= len(left),
                     half_either=half or 2 * score >= len(right),
                     three_or_half=score >= 3 or half, three=score >= 3,
                     lead_two=score - runner >= 2, two_exclusive=len(unique) >= 2,
                     separate=separate(left, right, unique))
        passed.update(name for name, keep in tests.items() if keep)
    return Decision(winner, frozenset(passed), frozenset(exclusive))


def blank(rules=RULES):
    return {rule: Counter(dict.fromkeys(FIELDS, 0)) for rule in ("raw", *rules)}


def tally(counts, target, removed, present, absent, control):
    """Use the deleted readings only to label the already decided outcomes."""
    restored = set().union(*(features(tokens) for tokens in removed))
    induced = bool(absent.exclusive) and absent.exclusive <= restored
    for rule, record in counts.items():
        correct = rule in present.passed and present.row == target
        alert = rule in absent.passed
        record["correct"] += correct
        record["wrong"] += rule in present.passed and present.row != target
        record["missing_row"] += alert
        record["induced"] += alert and induced
        record["stable"] += alert and bool(absent.exclusive) and not induced
        record["missing_work"] += rule in control.passed
        record["correct_on_induced"] += induced and correct
        record["spared"] += induced and correct and not alert


def evaluate(readings, controls, *, classify=decide, rules=RULES):
    counts = blank(rules)
    queries = 0
    for q in readings:
        pool = [(r.row, r.tokens) for r in readings if r.family[0] != q.family[0]]
        removed = [t for row, t in pool if row == q.row]
        if not removed:
            continue
        queries += 1
        available = [(row, t) for row, t in pool if row != q.row]
        tally(counts, q.row, removed, classify(q.tokens, pool),
              classify(q.tokens, available), classify(q.tokens, controls))
    return queries, counts


def pool_counts(works, rules=RULES):
    total = blank(rules)
    for counts in works:
        for rule, record in counts.items():
            total[rule].update(record)
    return total


def within_budget(base, kept, percent):
    return 100 * (base - kept) <= percent * base


def select(training, percent):
    """Minimize remaining induced alerts, then losses, then use plan order."""
    base = training["exclusive"]["correct"]
    if not base:
        return "exclusive"
    allowed = [r for r in RULES if within_budget(base, training[r]["correct"], percent)]
    return min(allowed, key=lambda r: (training[r]["induced"], -training[r]["correct"]))


def held_out(works, percent):
    selections = {}
    totals = Counter(dict.fromkeys(FIELDS, 0))
    for key, test in works.items():
        training = pool_counts(value for name, value in works.items() if name != key)
        rule = select(training, percent)
        totals.update(test[rule])
        base = test["exclusive"]["correct"]
        breach = not within_budget(base, test[rule]["correct"], percent) if base else None
        selections[key] = dict(rule=rule, breach=breach)
    return dict(totals=totals, selections=selections)


def panel_counts(folder, *, classify=decide, rules=RULES):
    prepared, controls = load_panel(folder)
    if prepared.keys() != EXPECTED.keys() or len(controls) != 506:
        raise ValueError("BF-15 panel changed")
    works = {}
    for name, (readings, _) in prepared.items():
        queries, counts = evaluate(readings, controls, classify=classify, rules=rules)
        raw, base = counts["raw"], counts["exclusive"]
        if (queries, raw["missing_row"], base["missing_row"], base["induced"],
            raw["missing_work"], base["missing_work"]) != EXPECTED[name]:
            raise ValueError(f"BF-15 counts changed for {name}")
        works[name] = counts
    return works


def run(folder):
    works = panel_counts(folder)
    return dict(pooled=pool_counts(works.values()), works=works,
                held_out={cap: held_out(works, cap) for cap in (5, 10)})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with the BF-15 snapshots")
    print(json.dumps(run(parser.parse_args().folder), indent=2, ensure_ascii=False))
