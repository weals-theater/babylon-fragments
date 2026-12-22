"""BF-22. Prioritize two-sided confirmation without removing any suggestion."""
import argparse
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
from typing import NamedTuple, Optional

import two_sided_context as bf21

BUDGET = 20
REGISTER_ORDER = ("creation", "erra", "ishtar", "theodicy", "ludlul", "counsels",
                  "shamash", "nabu", "gula")


class Suggestion(NamedTuple):
    key: bytes
    score: int
    confirmed: bool
    location: Optional[tuple] = None


def assignment(index):
    """Preassign independent opaque tie order and missing-row stress arm."""
    key = sha256(f"BF22:{index}".encode("ascii")).digest()
    mask = sha256(f"BF22-mask:{index}".encode("ascii")).digest()[0] < 128
    return key, mask


def rank_key(item, priority):
    return (priority and not item.confirmed, -item.score)


def order(items, priority=False):
    """Return the entire queue. Evaluation labels never enter the sort."""
    if len({item.key for item in items}) != len(items):
        raise ValueError("Duplicate query in review queue")
    return sorted(items, key=lambda item: (rank_key(item, priority), item.key))


def boundary(ranked, priority, correct):
    """Vary only the opaque ordering inside a tie crossing the cutoff."""
    if len(ranked) <= BUDGET:
        count = sum(x.key in correct for x in ranked)
        return dict(minimum=count, maximum=count, expected=str(count), split=False)
    cutoff = rank_key(ranked[BUDGET - 1], priority)
    fixed = [x for x in ranked if rank_key(x, priority) < cutoff]
    tied = [x for x in ranked if rank_key(x, priority) == cutoff]
    slots = BUDGET - len(fixed)
    before = sum(x.key in correct for x in fixed)
    hits = sum(x.key in correct for x in tied)
    return dict(minimum=before + max(0, slots - (len(tied) - hits)),
                maximum=before + min(slots, hits),
                expected=str(before + Fraction(slots * hits, len(tied))),
                split=slots < len(tied))


def compare(items, correct, withdrawn):
    """Only the evaluator maps opaque IDs to correct (work, row) locations."""
    base, boosted = order(items), order(items, True)
    if set(base) != set(boosted):
        raise ValueError("Priority changed the candidates")

    def review(ranked, priority):
        selected = ranked[:BUDGET]
        chosen = {x.key for x in selected}
        hits = chosen & correct.keys()
        stats = dict(correct=len(hits), rows=len({correct[k] for k in hits}),
                     confirmed=sum(x.confirmed for x in selected),
                     withdrawn=len(chosen & withdrawn),
                     **boundary(ranked, priority, correct))
        return chosen, hits, stats

    old, old_hits, baseline = review(base, False)
    new, new_hits, priority = review(boosted, True)
    return dict(available=len(items), recoverable=sum(x.key in correct for x in items),
                reviews=len(old), changed=len(new - old), gained=len(new_hits - old_hits),
                displaced=len(old_hits - new_hits), baseline=baseline, priority=priority)


def totals(queues):
    """Sum work-specific budgets, keeping a separate equal-work mean."""
    queues = list(queues)
    fields = ("available", "recoverable", "reviews", "changed", "gained", "displaced")
    result = {k: sum(q[k] for q in queues) for k in fields}
    deltas = [q["priority"]["correct"] - q["baseline"]["correct"] for q in queues if q["reviews"]]
    for method in ("baseline", "priority"):
        records = [q[method] for q in queues]
        sums = {k: sum(r[k] for r in records)
                for k in ("correct", "rows", "confirmed", "withdrawn", "minimum", "maximum", "split")}
        result[method] = dict(**sums, expected=str(sum(Fraction(r["expected"]) for r in records)))
    return dict(**result, active=len(deltas), improved=sum(d > 0 for d in deltas),
                declined=sum(d < 0 for d in deltas),
                mean_gain=str(Fraction(sum(deltas), len(deltas))) if deltas else None)


class Queue(NamedTuple):
    items: list
    correct: dict
    withdrawn: set


def build_queues(name, sample, assignments):
    """Select the mixed arm before checking whether it supplied a suggestion."""
    present, mixed, missing, foreign = [], [], [], []
    correct, withdrawn = {}, set()
    for trial in sample:
        key, mask = assignments[trial.index]
        if trial.correct:
            correct[key] = name, trial.row
        if mask:
            withdrawn.add(key)
        selected = missing if mask else present
        for decision, target, reference in ((trial.present, present, name),
                                            (trial.missing, missing, name),
                                            (trial.other, foreign, "XI")):
            if decision.metrics:
                item = Suggestion(key, decision.score, decision.metrics["both"],
                                  (reference, decision.winner))
                target.append(item)
                if target is selected:
                    mixed.append(item)
    labels = {k: v for k, v in correct.items() if k not in withdrawn}
    return dict(present=Queue(present, correct, set()), mixed=Queue(mixed, labels, withdrawn),
                missing_row=Queue(missing, {}, {x.key for x in missing}),
                missing_work=Queue(foreign, {}, set()))


def queues(name, sample, assignments):
    groups = build_queues(name, sample, assignments)
    present = groups["present"]
    work = dict(queries=len(sample), masked=len(groups["mixed"].withdrawn),
                present=compare(*present), mixed=compare(*groups["mixed"]),
                missing_row=compare(*groups["missing_row"]))
    return work, present.items, present.correct, groups["missing_work"].items


def load_trials(folder):
    panels, control = bf21.load_panels(folder)
    if tuple(panels) != REGISTER_ORDER:
        raise ValueError("Register order changed the assignment of opaque IDs")
    assignments = [assignment(i) for i in range(sum(len(p.centers) for p in panels.values()))]
    if len({key for key, _ in assignments}) != len(assignments):
        raise ValueError("Opaque IDs must be distinct")
    offset = 0
    batches, earlier = {}, {}
    for name, panel in panels.items():
        size = len(panel.centers)
        sample = list(bf21.trials(panel, control))
        earlier[name] = bf21.tally(size, sample)
        batches[name] = sample, assignments[offset:offset + size]
        offset += size

    counts = bf21.report(earlier)["pooled"]["counts"]
    if tuple(counts[k]["both"] for k in bf21.FIELDS) != (242, 0, 0, 0, 0):
        raise ValueError("BF-21 confirmation counts changed")
    return batches


def run(folder):
    works, correct = {}, {}
    present, foreign = [], []
    for name, (sample, assignments) in load_trials(folder).items():
        work, candidates, labels, other = queues(name, sample, assignments)
        works[name] = work
        present.extend(candidates)
        correct.update(labels)
        foreign.extend(other)
    summary = {arm: totals(w[arm] for w in works.values())
               for arm in ("present", "mixed", "missing_row")}
    primary = summary["present"]
    passed = primary["improved"] >= 2 and primary["gained"] > primary["displaced"]
    return dict(prediction_met=passed, queries=sum(w["queries"] for w in works.values()),
                masked=sum(w["masked"] for w in works.values()), per_work=summary,
                global_twenty=compare(present, correct, set()),
                missing_work=compare(foreign, {}, set()), works=works)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with the nine BF-15 displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
