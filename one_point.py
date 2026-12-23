"""BF-26. Limit the score gap when deferring confirmed repeat locations."""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from batch_transfer import ARMS, LATER, NEW, combine, load, search, totals
from match import order_batch
from top_twenty import BUDGET, REGISTER_ORDER
from two_sided_context import load_panels

RULES = ("score", "tie", "one", "default")


def mark(ranked):
    """Freeze first occurrences in confirmed-first score order before any moves."""
    seen = set()
    for hit in ranked:
        if not hit["confirmed"]:
            break
        location = hit["work"], hit["row"]
        yield hit, location in seen
        seen.add(location)


def defer(ranked, allowance=1):
    """A first can pass a repeat by at most the allowance in original points."""
    if type(allowance) is not int or allowance < 0:
        raise ValueError("Expected a nonnegative integer allowance")
    marked = list(mark(ranked))

    def priority(item):
        hit, repeat = item
        # For a repeat one point stronger, the first wins the adjusted tie.
        return -hit["score"] + allowance * repeat, repeat

    marked.sort(key=priority)
    return [hit for hit, _ in marked] + ranked[len(marked):]


def locations(hits, correct):
    return [correct[h["id"]] for h in hits if h["id"] in correct]


def ceiling(ranked, correct, budget=BUDGET):
    """Retrospective maximum with no fewer correct calls than the score prefix."""
    selected = ranked[:budget]
    original = locations(selected, correct)
    best = len(set(original))
    # A stable prefix can exchange only its last repeats for the next firsts.
    # Each additional exchange spans a weakly wider original score gap.
    marked = list(mark(ranked))
    outgoing = [i for i, (_, repeat) in enumerate(marked[:budget]) if repeat]
    incoming = (h for h, repeat in marked[budget:] if not repeat)
    for i, first in zip(reversed(outgoing), incoming):
        if selected[i]["score"] - first["score"] > 1:
            break
        selected[i] = first
        current = locations(selected, correct)
        if len(current) >= len(original):
            best = max(best, len(set(current)))
    return best


def orders(hits):
    ranked = order_batch(hits, diversity=False)
    queues = dict(score=ranked, tie=defer(ranked, 0), one=defer(ranked),
                  default=order_batch(hits))
    keys = {h["id"] for h in ranked}
    if len(keys) != len(ranked):
        raise ValueError("Repeated study ID")
    split = sum(h["confirmed"] for h in ranked)
    for name, queue in queues.items():
        if (len(queue) != len(ranked) or {h["id"] for h in queue} != keys
                or queue[split:] != ranked[split:]):
            raise ValueError("Changed candidate set or unconfirmed suffix")
        if name in ("tie", "one"):
            # Compare with every preceding score, including nonadjacent moves.
            lowest = float("inf")
            for h in queue[:split]:
                if h["score"] - lowest > int(name == "one"):
                    raise ValueError("Exceeded the original score allowance")
                lowest = min(lowest, h["score"])
    return queues


def compare(batch, seed=None):
    hits, correct = batch.hits, batch.correct
    if seed is not None:
        prefix = f"BF23:{seed}:".encode("ascii")

        def alternate(key):
            return sha256(prefix + bytes.fromhex(key)).hexdigest()

        hits = [dict(h, id=alternate(h["id"])) for h in hits]
        correct = {alternate(k): value for k, value in correct.items()}

    ranked = orders(hits)
    reviewed = {rule: locations(queue[:BUDGET], correct) for rule, queue in ranked.items()}
    base = set(reviewed["score"])
    extra = set(reviewed["default"]) - base
    result = {}
    for rule, calls in reviewed.items():
        rows = set(calls)
        result[rule] = dict(correct=len(calls), rows=len(rows), gained=len(rows - base),
                            lost=len(base - rows), retained=len(rows & extra))
    if seed is None:
        limit = ceiling(ranked["score"], correct)
        for rule in ("tie", "one"):
            if len(reviewed[rule]) >= len(reviewed["score"]) and result[rule]["rows"] > limit:
                raise ValueError("Legal prefix exceeded its maximum")
        result["counts"] = dict(available=len(hits), recoverable=len(correct),
                                reviews=min(BUDGET, len(hits)), ceiling=limit)
    return result


def sensitivity(batches):
    """Use the same alternate tie IDs for all methods, with masks held fixed."""
    trials = [[compare(batch, seed) for batch in batches] for seed in range(100)]
    result = {}
    for rule in RULES[1:]:
        def changes(key):
            return [sum(w[rule][key] - w["score"][key] for w in sample) for sample in trials]

        rows, calls = changes("rows"), changes("correct")
        result[rule] = dict(rows=[min(rows), max(rows)], correct=[min(calls), max(calls)],
                            declines=sum(n < 0 for n in calls),
                            any_work_declines=sum(any(w[rule]["correct"] < w["score"]["correct"]
                                                      for w in sample) for sample in trials))
    return result


def panel(groups):
    works = {name: {arm: compare(g[arm]) for arm in ARMS} for name, g in groups.items()}
    fixed = {arm: {field: totals(w[arm][field] for w in works.values())
                   for field in (*RULES, "counts")} for arm in ARMS}
    present = [g["present"] for g in groups.values()]
    global_queue = combine(present)
    fixed["global_twenty"] = compare(global_queue)
    fixed["missing_work"] = compare(combine(g["missing_work"] for g in groups.values()))
    ties = dict(present=sensitivity(present), mixed=sensitivity([g["mixed"] for g in groups.values()]),
                global_twenty=sensitivity([global_queue]))
    return dict(fixed=fixed, ties=ties, works=works)


def searches(panels, control):
    groups, offset = {}, 0
    for name, source in panels.items():
        groups[name], _ = search(name, source, control, offset)
        offset += len(source.centers)
    return groups


def check(report, expected):
    """BF-23 to BF-25 checkpoints for both budgets and both negative controls."""
    for arm, values in expected.items():
        r = report["fixed"][arm]
        observed = (r["counts"]["available"], r["counts"]["reviews"],
                    r["score"]["correct"], r["score"]["rows"], r["tie"]["rows"],
                    r["default"]["correct"], r["default"]["rows"])
        if observed != values or r["tie"]["correct"] != r["score"]["correct"]:
            raise ValueError(f"Earlier {arm} result changed")


def run(folder):
    panels, control, _ = load(folder)
    groups = searches(panels, control)
    new = panel({k: groups[k] for k in NEW})
    related = panel({k: groups[k] for k in LATER})
    earlier, xi = load_panels(folder)
    if tuple(earlier) != REGISTER_ORDER:
        raise ValueError("BF-23 register changed")
    development = panel(searches(earlier, xi))
    check(new, dict(present=(728, 131, 122, 67, 69, 122, 85), mixed=(499, 122, 103, 78, 78, 102, 80),
                    global_twenty=(728, 20, 20, 10, 10, 20, 20), missing_row=(251, 101, 0, 0, 0, 0, 0),
                    missing_work=(74, 20, 0, 0, 0, 0, 0)))
    check(related, dict(present=(256, 50, 46, 22, 22, 46, 32), mixed=(151, 47, 40, 30, 30, 40, 32),
                        global_twenty=(256, 20, 20, 10, 10, 20, 20), missing_row=(68, 33, 0, 0, 0, 0, 0),
                        missing_work=(41, 20, 0, 0, 0, 0, 0)))
    check(development, dict(present=(996, 154, 151, 81, 81, 151, 109), mixed=(699, 150, 134, 96, 103, 134, 113),
                            global_twenty=(996, 20, 20, 10, 12, 20, 20), missing_row=(327, 117, 0, 0, 0, 0, 0),
                            missing_work=(121, 20, 0, 0, 0, 0, 0)))
    main = new["fixed"]["present"]["one"]
    precise = main["correct"] >= 122 and new["fixed"]["mixed"]["one"]["correct"] >= 103
    return dict(prediction_met=main["rows"] > 69 and precise,
                full_retention=main["retained"] == 18 and precise,
                new=new, related=related, development=development)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with BF-24 and BF-23 displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
