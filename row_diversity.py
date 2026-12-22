"""BF-23. Count distinct correct rows at a fixed review budget."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from top_twenty import BUDGET, Queue, build_queues, load_trials, order, rank_key

EQUAL = ("confirmed_firsts", "fill_one", "fill_two")
ARMS = ("present", "mixed", "missing_row")


def defer(items, limit):
    """Partition stably by predicted row, with no access to the answer key."""
    if limit < 1:
        raise ValueError("The limit must be positive")
    seen = Counter()
    first, repeats = [], []
    for item in items:
        if item.location is None or item.location[1] is None:
            raise ValueError("Missing predicted reference location")
        seen[item.location] += 1
        if seen[item.location] <= limit:
            first.append(item)
        else:
            repeats.append(item)
    return first, repeats


def variants(ranked):
    """Yield full permutations and the length of the reviewable prefix."""
    budget = min(BUDGET, len(ranked))
    yield "baseline", ranked, budget
    split = sum(x.confirmed for x in ranked)
    first, repeats = defer(ranked[:split], 1)
    yield "confirmed_firsts", first + repeats + ranked[split:], budget
    for limit, name in ((1, "one"), (2, "two")):
        first, repeats = defer(ranked, limit)
        reordered = first + repeats
        yield "cap_" + name, reordered, min(budget, len(first))
        yield "fill_" + name, reordered, budget


def measure(selected, original, correct):
    """Use an equally long baseline prefix even if the cap leaves slots open."""
    def count(items):
        hits = [correct[x.key] for x in items if x.key in correct]
        return len(hits), set(hits)

    n = len(selected)
    before, old = count(original[:n])
    after, new = count(selected)
    return dict(reviews=n, correct=after, rows=len(new), gained=len(new - old),
                lost=len(old - new), baseline_correct=before, baseline_rows=len(old),
                vacancies=min(BUDGET, len(original)) - n)


def evaluate(queue, seed=None):
    ranked = order(queue.items, priority=True)
    if seed is not None:
        prefix = f"BF23:{seed}:".encode("ascii")
        ranked.sort(key=lambda x: (rank_key(x, True), sha256(prefix + x.key).digest()))
    return {rule: measure(items[:n], ranked, queue.correct) for rule, items, n in variants(ranked)}


def pooled(reports):
    """Each report covers a different target work, so row counts are additive."""
    result = {}
    for report in reports:
        for rule, stats in report.items():
            result.setdefault(rule, Counter()).update(stats)
    return result


def combine(queues):
    """Pool before ranking for the global and single-reference XI checks."""
    items, correct, withdrawn = [], {}, set()
    for queue in queues:
        items.extend(queue.items)
        correct.update(queue.correct)
        withdrawn.update(queue.withdrawn)
    return Queue(items, correct, withdrawn)


def tie_ranges(queues):
    """Pair each alternate tie order with its own uncapped baseline."""
    changes = {rule: {"rows": [], "correct": []} for rule in EQUAL}
    for seed in range(100):
        results = pooled(evaluate(q, seed) for q in queues)
        for rule, metrics in changes.items():
            for field, values in metrics.items():
                values.append(results[rule][field] - results["baseline"][field])
    return {rule: {field: [min(v), max(v)] for field, v in metrics.items()}
            for rule, metrics in changes.items()}


def check(queues, results, expected):
    base = results["baseline"]
    actual = (sum(len(q.items) for q in queues), base["reviews"], base["correct"], base["rows"])
    if actual != expected:
        raise ValueError("BF-22 queue changed")
    for rule in EQUAL:
        if results[rule]["reviews"] != base["reviews"]:
            raise ValueError("Unequal review budgets")


def run(folder):
    groups = {name: build_queues(name, sample, assignments)
              for name, (sample, assignments) in load_trials(folder).items()}
    arms = {arm: [g[arm] for g in groups.values()] for arm in ARMS}
    global_queue = combine(arms["present"])
    xi = combine(g["missing_work"] for g in groups.values())
    works = {name: {arm: evaluate(g[arm]) for arm in ARMS} for name, g in groups.items()}
    totals = {arm: pooled(w[arm] for w in works.values()) for arm in ARMS}
    global_twenty, missing_work = evaluate(global_queue), evaluate(xi)

    check(arms["present"], totals["present"], (996, 154, 151, 81))
    check(arms["mixed"], totals["mixed"], (699, 150, 134, 96))
    check(arms["missing_row"], totals["missing_row"], (327, 117, 0, 0))
    check([global_queue], global_twenty, (996, 20, 20, 10))
    check([xi], missing_work, (121, 20, 0, 0))

    primary = totals["present"]["confirmed_firsts"]
    per_work = [w["present"]["confirmed_firsts"] for w in works.values()]
    improved = sum(s["rows"] > s["baseline_rows"] for s in per_work)
    passed = (primary["rows"] - primary["baseline_rows"] >= 10 and improved >= 2
              and primary["correct"] >= primary["baseline_correct"])
    ties = dict(present=tie_ranges(arms["present"]), mixed=tie_ranges(arms["mixed"]),
                global_twenty=tie_ranges([global_queue]))
    return dict(prediction_met=passed, improved_works=improved, per_work=totals,
                global_twenty=global_twenty, missing_work=missing_work, ties=ties, works=works)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with the nine BF-15 displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
