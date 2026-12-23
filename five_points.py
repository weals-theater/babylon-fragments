"""BF-30. Count correct calls and distinct rows when repeats may move by five points."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path

from batch_transfer import ARMS, LATER, NEW, combine, load, search, totals
from match import order_batch
from top_twenty import BUDGET, REGISTER_ORDER
from two_sided_context import load_panels

LIMITS = {"tie": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5}
RULES = ("score", *LIMITS, "default")
BASES = ("score", "four")


def mark(ranked):
    """Freeze first occurrences in confirmed-first score order before any moves."""
    seen = set()
    for hit in ranked:
        if not hit["confirmed"]:
            break
        location = hit["work"], hit["row"]
        yield hit, location in seen
        seen.add(location)


def defer(ranked, allowance=5):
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
        if selected[i]["score"] - first["score"] > LIMITS["five"]:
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


def exchanges(before, after, correct):
    """Distinguish replacements of correct calls from a drop in precision."""
    old = {h["id"] for h in before}
    new = {h["id"] for h in after}
    old_rows = set(locations(before, correct))
    new_rows = set(locations(after, correct))
    displaced = len((old - new) & correct.keys())
    replacements = len((new - old) & correct.keys())
    return dict(swaps=len(old - new), displaced=displaced, replacements=replacements,
                net_loss=displaced - replacements,
                gained=len(new_rows - old_rows), lost=len(old_rows - new_rows))


def wrong_entrants(before, after, correct, withdrawn):
    """Describe incoming errors when the five-point list loses to four points."""
    previous = {h["id"] for h in before}
    incoming = Counter()
    for h in after:
        key = h["id"]
        if key not in previous and key not in correct:
            source = "withdrawn" if key in withdrawn else "present"
            incoming[f'{source}_{h["score"]}'] += 1
    return incoming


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
    top = {k: v[:BUDGET] for k, v in ranked.items()}
    reviewed = {name: locations(queue, correct) for name, queue in top.items()}
    base = set(reviewed["score"])
    extra = set(reviewed["default"]) - base
    result = {}
    for rule, calls in reviewed.items():
        rows = set(calls)
        result[rule] = dict(correct=len(calls), rows=len(rows), gained=len(rows - base),
                            lost=len(base - rows), retained=len(rows & extra))
    for name in BASES:
        result["vs_" + name] = exchanges(top[name], top["five"], correct)
    result["errors"] = Counter()
    if result["five"]["correct"] < result["four"]["correct"]:
        result["errors"] = wrong_entrants(top["four"], top["five"], correct, withdrawn)
    if seed is None:
        limits = bounds(ranked["score"], correct)
        for rule in LIMITS:
            if len(reviewed[rule]) >= len(reviewed["score"]) and result[rule]["rows"] > limits["ceiling"]:
                raise ValueError("Legal prefix exceeded its maximum")
        result["counts"] = dict(available=len(hits), recoverable=len(correct),
                                reviews=len(top["score"]), **limits)
    return result


def span(values):
    return [min(values), max(values)]


def ranges(trials):
    """Use paired changes for each order, including net and gross call losses."""
    result = {}
    for name in (*RULES[1:], "vs_four"):
        rule, base = ("five", "four") if name == "vs_four" else (name, "score")
        rows = [t[rule]["rows"] - t[base]["rows"] for t in trials]
        calls = [t[rule]["correct"] - t[base]["correct"] for t in trials]
        result[name] = dict(rows=span(rows), correct=span(calls),
                            declines=sum(n < 0 for n in calls))
        if rule == "five":
            changes = [t["vs_" + base] for t in trials]
            for field in ("swaps", "displaced", "replacements", "gained", "lost"):
                result[name][field] = span([x[field] for x in changes])
            result[name]["paired_counts"] = Counter(f"{r},{c}" for r, c in zip(rows, calls))
    # The two differences must refer to the same tie order and fixed mask.
    result["joint"] = Counter()
    for trial in trials:
        baseline = trial["score"]["correct"]
        four = trial["four"]["correct"] - baseline
        five = trial["five"]["correct"] - baseline
        result["joint"][f"{four},{five}"] += 1
    return result


def sensitivity(batches):
    """Aggregate each shared tie order across works before taking ranges."""
    trials = {name: [compare(batch, seed) for seed in range(100)]
              for name, batch in batches.items()}
    fields = (*RULES, "vs_score", "vs_four")
    pooled = [{field: totals(t[field] for t in sample) for field in fields}
              for sample in zip(*trials.values())]
    errors = {k: totals(t["errors"] for t in work) for k, work in trials.items()}
    return dict(pooled=ranges(pooled), works={k: ranges(t) for k, t in trials.items()},
                incoming_errors={k: v for k, v in errors.items() if v})


def panel(groups):
    works = {name: {arm: compare(g[arm]) for arm in ARMS} for name, g in groups.items()}
    fixed = {arm: {field: totals(w[arm][field] for w in works.values())
                   for field in (*RULES, "vs_score", "vs_four", "errors", "counts")} for arm in ARMS}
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
    """Check earlier orders before reporting the five-point comparison."""
    prior = ("tie", "one", "two", "three", "four")
    for arm, values in expected.items():
        r = report["fixed"][arm]
        observed = (r["counts"]["available"], r["counts"]["reviews"], r["score"]["correct"],
                    *(r[k]["rows"] for k in ("score", *prior)),
                    r["default"]["correct"], r["default"]["rows"])
        changed = any(r[k]["correct"] != r["score"]["correct"] for k in prior)
        if observed != values or changed:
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
    # Available, reviews, score correct, rows (score through four), default correct and rows.
    check(new, dict(present=(728, 131, 122, 67, 69, 72, 75, 79, 81, 122, 85),
                    mixed=(499, 122, 103, 78, 78, 78, 79, 79, 80, 102, 80),
                    global_twenty=(728, 20, 20, 10, 10, 14, 15, 16, 18, 20, 20),
                    missing_row=(251, 101, 0, 0, 0, 0, 0, 0, 0, 0, 0),
                    missing_work=(74, 20, 0, 0, 0, 0, 0, 0, 0, 0, 0)))
    check(related, dict(present=(256, 50, 46, 22, 22, 25, 26, 29, 30, 46, 32),
                        mixed=(151, 47, 40, 30, 30, 32, 32, 32, 32, 40, 32),
                        global_twenty=(256, 20, 20, 10, 10, 12, 15, 16, 17, 20, 20),
                        missing_row=(68, 33, 0, 0, 0, 0, 0, 0, 0, 0, 0),
                        missing_work=(41, 20, 0, 0, 0, 0, 0, 0, 0, 0, 0)))
    check(development, dict(present=(996, 154, 151, 81, 81, 91, 102, 104, 107, 151, 109),
                            mixed=(699, 150, 134, 96, 103, 104, 111, 111, 113, 134, 113),
                            global_twenty=(996, 20, 20, 10, 12, 16, 19, 19, 20, 20, 20),
                            missing_row=(327, 117, 0, 0, 0, 0, 0, 0, 0, 0, 0),
                            missing_work=(121, 20, 0, 0, 0, 0, 0, 0, 0, 0, 0)))
    mixed = new["ties"]["mixed"]["pooled"]
    if (mixed["four"]["declines"] != 83 or mixed["four"]["correct"] != [-2, 0]
            or mixed["four"]["rows"] != [0, 2] or mixed["three"]["declines"] != 50):
        raise ValueError("BF-29 mixed tie results changed")
    main = new["fixed"]["present"]["five"]
    counts = new["fixed"]["mixed"]
    loss = counts["five"]["correct"] < counts["four"]["correct"]
    return dict(present_prediction=main["rows"] > 81 and main["correct"] >= 122,
                mixed_prediction=loss or mixed["vs_four"]["declines"] > 0,
                new=new, related=related, development=development)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with BF-24 and BF-23 displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
