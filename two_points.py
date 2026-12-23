"""BF-27. Test two-point deferral against score, ties, one point and the default."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from batch_transfer import ARMS, LATER, NEW, combine, load, search, totals
from match import order_batch
from top_twenty import BUDGET, REGISTER_ORDER
from two_sided_context import load_panels

LIMITS = {"tie": 0, "one": 1, "two": 2}
RULES = ("score", *LIMITS, "default")


def mark(ranked):
    """Freeze first occurrences in confirmed-first score order before any moves."""
    seen = set()
    for hit in ranked:
        if not hit["confirmed"]:
            break
        location = hit["work"], hit["row"]
        yield hit, location in seen
        seen.add(location)


def defer(ranked, allowance=2):
    """A first can pass a repeat by at most the allowance in original points."""
    if type(allowance) is not int or allowance < 0:
        raise ValueError("Expected a nonnegative integer allowance")
    marked = list(mark(ranked))

    def priority(item):
        hit, repeat = item
        # Firsts win adjusted ties. Original scores remain available for checks.
        return -hit["score"] + allowance * repeat, repeat

    marked.sort(key=priority)
    return [hit for hit, _ in marked] + ranked[len(marked):]


def locations(hits, correct):
    return [correct[h["id"]] for h in hits if h["id"] in correct]


def bounds(ranked, correct, budget=BUDGET):
    """Evaluate legal top sets after ranking, holding score-order precision fixed."""
    if type(budget) is not int or budget < 0:
        raise ValueError("Expected a nonnegative review budget")
    selected = ranked[:budget]
    original = locations(selected, correct)
    best, selections, unsafe = len(set(original)), 1, 0

    # Stability forces the last selected repeats to yield to the next firsts.
    # The largest crossed gap never decreases as the exchange grows.
    marked = list(mark(ranked))
    outgoing = [i for i, (_, repeat) in enumerate(marked[:budget]) if repeat]
    incoming = (hit for hit, repeat in marked[budget:] if not repeat)
    for i, first in zip(reversed(outgoing), incoming):
        if selected[i]["score"] - first["score"] > LIMITS["two"]:
            break
        selected[i] = first
        selections += 1
        current = locations(selected, correct)
        if len(current) < len(original):
            unsafe += 1
        else:
            best = max(best, len(set(current)))
    return dict(ceiling=best, selections=selections, unsafe=unsafe)


def orders(hits):
    ranked = order_batch(hits, diversity=False)
    queues = {"score": ranked, "default": order_batch(hits)}
    queues.update({name: defer(ranked, gap) for name, gap in LIMITS.items()})
    keys = {h["id"] for h in ranked}
    if len(keys) != len(ranked):
        raise ValueError("Repeated study ID")
    marked = list(mark(ranked))
    split = len(marked)
    first = [h["id"] for h, repeat in marked if not repeat]
    repeats = [h["id"] for h, repeat in marked if repeat]
    seen_first = set(first)
    for name, queue in queues.items():
        head = [h["id"] for h in queue[:split]]
        if (queue[split:] != ranked[split:]
                or [k for k in head if k in seen_first] != first
                or [k for k in head if k not in seen_first] != repeats):
            raise ValueError("Changed candidate set, internal order or unconfirmed suffix")
        if name in LIMITS:
            # Include nonadjacent crossings when checking the original score gap.
            lowest = float("inf")
            for h in queue[:split]:
                if h["score"] - lowest > LIMITS[name]:
                    raise ValueError("Exceeded the original score allowance")
                lowest = min(lowest, h["score"])
    return queues


def compare(batch, seed=None):
    hits, correct, withdrawn = batch
    if seed is not None:
        prefix = f"BF23:{seed}:".encode("ascii")

        def alternate(key):
            return sha256(prefix + bytes.fromhex(key)).hexdigest()

        hits = [dict(h, id=alternate(h["id"])) for h in hits]
        correct = {alternate(k): value for k, value in correct.items()}
        withdrawn = {alternate(k) for k in withdrawn}

    ranked = orders(hits)
    reviewed = {rule: locations(queue[:BUDGET], correct) for rule, queue in ranked.items()}
    base = set(reviewed["score"])
    extra = set(reviewed["default"]) - base
    result = {}
    for rule, calls in reviewed.items():
        rows = set(calls)
        result[rule] = dict(correct=len(calls), rows=len(rows), gained=len(rows - base),
                            lost=len(base - rows), retained=len(rows & extra))
    if seed is not None and result["two"]["correct"] < result["one"]["correct"]:
        # Post hoc diagnostic. Attribute a score gap only for one-for-one changes.
        old = {h["id"]: h["score"] for h in ranked["one"][:BUDGET]}
        new = {h["id"]: h["score"] for h in ranked["two"][:BUDGET]}
        entered, left = new.keys() - old.keys(), old.keys() - new.keys()
        if len(entered) == len(left) == 1:
            incoming, = entered
            outgoing, = left
            source = "withdrawn" if incoming in withdrawn else "present"
            result["exchange"] = f'{source}_{old[outgoing]}_to_{new[incoming]}'
        else:
            result["exchange"] = "multiple"
    if seed is None:
        limits = bounds(ranked["score"], correct)
        for rule in LIMITS:
            if len(reviewed[rule]) >= len(reviewed["score"]) and result[rule]["rows"] > limits["ceiling"]:
                raise ValueError("Legal prefix exceeded its maximum")
        one, two = set(reviewed["one"]), set(reviewed["two"])
        result["counts"] = dict(available=len(hits), recoverable=len(correct),
                                reviews=min(BUDGET, len(hits)), **limits,
                                gained_vs_one=len(two - one), lost_vs_one=len(one - two))
    return result


def ranges(trials):
    """Compare each alternative with its own paired baseline."""
    result = {}
    for name in (*RULES[1:], "vs_one"):
        rule, base = ("two", "one") if name == "vs_one" else (name, "score")
        rows = [t[rule]["rows"] - t[base]["rows"] for t in trials]
        calls = [t[rule]["correct"] - t[base]["correct"] for t in trials]
        result[name] = dict(rows=[min(rows), max(rows)], correct=[min(calls), max(calls)],
                            declines=sum(n < 0 for n in calls))
        if name == "two":
            result[name]["paired_counts"] = Counter(f"{r},{c}" for r, c in zip(rows, calls))
    return result


def sensitivity(batches):
    """Keep masks fixed. Sum the same seed across works before taking ranges."""
    trials = {name: [compare(batch, seed) for seed in range(100)]
              for name, batch in batches.items()}
    pooled = [{rule: totals(t[rule] for t in sample) for rule in RULES}
              for sample in zip(*trials.values())]
    exchanges = {name: Counter(t["exchange"] for t in work if "exchange" in t)
                 for name, work in trials.items()}
    return dict(pooled=ranges(pooled), works={k: ranges(t) for k, t in trials.items()},
                loss_exchanges={k: v for k, v in exchanges.items() if v})


def panel(groups):
    works = {name: {arm: compare(g[arm]) for arm in ARMS} for name, g in groups.items()}
    fixed = {arm: {field: totals(w[arm][field] for w in works.values())
                   for field in (*RULES, "counts")} for arm in ARMS}
    present = {k: g["present"] for k, g in groups.items()}
    global_queue = combine(present.values())
    fixed["global_twenty"] = compare(global_queue)
    fixed["missing_work"] = compare(combine(g["missing_work"] for g in groups.values()))
    ties = dict(present=sensitivity(present),
                mixed=sensitivity({k: g["mixed"] for k, g in groups.items()}),
                global_twenty=sensitivity({"global": global_queue}))
    return dict(fixed=fixed, ties=ties, works=works)


def searches(panels, control):
    groups, offset = {}, 0
    for name, source in panels.items():
        groups[name], _ = search(name, source, control, offset)
        offset += len(source.centers)
    return groups


def check(report, expected):
    """Check earlier orders before reporting the two-point comparison."""
    for arm, values in expected.items():
        r = report["fixed"][arm]
        observed = (r["counts"]["available"], r["counts"]["reviews"], r["score"]["correct"],
                    r["score"]["rows"], r["tie"]["rows"], r["one"]["rows"],
                    r["default"]["correct"], r["default"]["rows"])
        if observed != values or any(r[k]["correct"] != r["score"]["correct"] for k in ("tie", "one")):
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
    check(new, dict(present=(728, 131, 122, 67, 69, 72, 122, 85),
                    mixed=(499, 122, 103, 78, 78, 78, 102, 80),
                    global_twenty=(728, 20, 20, 10, 10, 14, 20, 20),
                    missing_row=(251, 101, 0, 0, 0, 0, 0, 0),
                    missing_work=(74, 20, 0, 0, 0, 0, 0, 0)))
    check(related, dict(present=(256, 50, 46, 22, 22, 25, 46, 32),
                        mixed=(151, 47, 40, 30, 30, 32, 40, 32),
                        global_twenty=(256, 20, 20, 10, 10, 12, 20, 20),
                        missing_row=(68, 33, 0, 0, 0, 0, 0, 0),
                        missing_work=(41, 20, 0, 0, 0, 0, 0, 0)))
    check(development, dict(present=(996, 154, 151, 81, 81, 91, 151, 109),
                            mixed=(699, 150, 134, 96, 103, 104, 134, 113),
                            global_twenty=(996, 20, 20, 10, 12, 16, 20, 20),
                            missing_row=(327, 117, 0, 0, 0, 0, 0, 0),
                            missing_work=(121, 20, 0, 0, 0, 0, 0, 0)))
    main = new["fixed"]["present"]["two"]
    precise = main["correct"] >= 122 and new["fixed"]["mixed"]["two"]["correct"] >= 103
    return dict(prediction_met=main["rows"] > 72 and precise,
                full_retention=main["retained"] == 18 and precise,
                new=new, related=related, development=development)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with BF-24 and BF-23 displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
