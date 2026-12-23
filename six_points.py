"""BF-31. Count distinct rows, correct calls and substitutions at a six-point gap."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from typing import NamedTuple

from batch_transfer import ARMS, LATER, NEW, combine, load, search, totals
from match import order_batch
from top_twenty import BUDGET, REGISTER_ORDER
from two_sided_context import load_panels


class GapStudy(NamedTuple):
    """Consecutive score gaps starting at zero. Compare the last two limits."""
    limits: tuple
    track_order: bool = False

    @property
    def max_gap(self):
        return len(self.limits) - 1

    @property
    def current(self):
        return self.limits[-1]

    @property
    def previous(self):
        return self.limits[-2]

    @property
    def bases(self):
        return ("score", self.previous, "default")

    @property
    def fields(self):
        return ("score", *self.limits, "default", *("vs_" + name for name in self.bases))


BF31 = GapStudy(("tie", "one", "two", "three", "four", "five", "six"))

# Keep the original BF-31 constants available to scripts importing this module.
LIMITS = {name: gap for gap, name in enumerate(BF31.limits)}
RULES = ("score", *BF31.limits, "default")
BASES = BF31.bases
FIELDS = BF31.fields


def mark(ranked):
    """Freeze first occurrences in confirmed-first score order before any moves."""
    seen = set()
    for hit in ranked:
        if not hit["confirmed"]:
            break
        location = hit["work"], hit["row"]
        yield hit, location in seen
        seen.add(location)


def defer(ranked, allowance=6):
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


def bounds(ranked, correct, budget=BUDGET, *, study=BF31):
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
        if selected[i]["score"] - first["score"] > study.max_gap:
            break
        selected[i] = first
        selections += 1
        current = locations(selected, correct)
        if len(current) < len(original):
            unsafe += 1
        else:
            best = max(best, len(set(current)))
    return dict(ceiling=best, selections=selections, unsafe=unsafe)


def orders(hits, *, study=BF31):
    ranked = order_batch(hits, diversity=False)
    queues = {"score": ranked, "default": order_batch(hits)}
    limits = {name: gap for gap, name in enumerate(study.limits)}
    queues.update({name: defer(ranked, gap) for name, gap in limits.items()})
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
        if name in limits:
            # Include nonadjacent crossings when checking the original score gap.
            lowest = float("inf")
            for h in queue[:split]:
                if h["score"] - lowest > limits[name]:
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


ORDER_FIELDS = ("moved", "prefixes", "row_wins", "row_losses", "call_wins", "call_losses")


def prefix_changes(before, after, correct):
    """Count changed ranks and compare all shorter nonempty review budgets."""
    if len(before) != len(after):
        raise ValueError("Both rankings must have the same review count")

    def prefixes(queue):
        rows = set()
        calls = 0
        for hit in queue[:-1]:
            key = hit["id"]
            if key in correct:
                rows.add(correct[key])
                calls += 1
            yield len(rows), calls

    moved = sum(a["id"] != b["id"] for a, b in zip(before, after))
    row_wins = row_losses = call_wins = call_losses = 0
    for (r0, c0), (r1, c1) in zip(prefixes(before), prefixes(after)):
        row_wins += r1 > r0
        row_losses += r1 < r0
        call_wins += c1 > c0
        call_losses += c1 < c0
    return dict(moved=moved, prefixes=max(0, len(before) - 1),
                row_wins=row_wins, row_losses=row_losses,
                call_wins=call_wins, call_losses=call_losses)


def wrong_entrants(before, after, correct, withdrawn):
    """Describe incoming errors when the wider limit loses a correct call."""
    previous = {h["id"] for h in before}
    incoming = Counter()
    for h in after:
        key = h["id"]
        if key not in previous and key not in correct:
            source = "withdrawn" if key in withdrawn else "present"
            incoming[f'{source}_{h["score"]}'] += 1
    return incoming


def compare(batch, seed=None, *, study=BF31):
    hits, correct, withdrawn = batch
    if seed is not None:
        prefix = f"BF23:{seed}:".encode("ascii")

        def alternate(key):
            return sha256(prefix + bytes.fromhex(key)).hexdigest()

        hits = [dict(h, id=alternate(h["id"])) for h in hits]
        correct = {alternate(k): value for k, value in correct.items()}
        withdrawn = {alternate(k) for k in withdrawn}

    ranked = orders(hits, study=study)
    top = {k: v[:BUDGET] for k, v in ranked.items()}
    reviewed = {name: locations(queue, correct) for name, queue in top.items()}
    base = set(reviewed["score"])
    extra = set(reviewed["default"]) - base
    result = {}
    for rule, calls in reviewed.items():
        rows = set(calls)
        result[rule] = dict(correct=len(calls), rows=len(rows), gained=len(rows - base),
                            lost=len(base - rows), retained=len(rows & extra))
    previous, current = study.previous, study.current
    for name in study.bases:
        change = exchanges(top[name], top[current], correct)
        if study.track_order:
            change.update(prefix_changes(top[name], top[current], correct))
        result["vs_" + name] = change
    result["errors"] = Counter()
    result["correct_exit_scores"] = Counter()
    if result[current]["correct"] < result[previous]["correct"]:
        result["errors"] = wrong_entrants(top[previous], top[current], correct, withdrawn)
        # Count both sides separately. Several substitutions can happen at once.
        kept = {h["id"] for h in top[current]}
        result["correct_exit_scores"].update(
            h["score"] for h in top[previous] if h["id"] in correct and h["id"] not in kept
        )
    if seed is None:
        limits = bounds(ranked["score"], correct, study=study)
        for rule in study.limits:
            if len(reviewed[rule]) >= len(reviewed["score"]) and result[rule]["rows"] > limits["ceiling"]:
                raise ValueError("Legal prefix exceeded its maximum")
        result["counts"] = dict(available=len(hits), recoverable=len(correct),
                                reviews=len(top["score"]), **limits)
    return result


def span(values):
    return [min(values), max(values)]


def ranges(trials, *, study=BF31):
    """Use paired changes for each order, including net and gross call losses."""
    result = {}
    comparisons = [(rule, rule, "score") for rule in (*study.limits, "default")]
    comparisons.extend(("vs_" + base, study.current, base) for base in study.bases[1:])
    for name, rule, base in comparisons:
        rows = [t[rule]["rows"] - t[base]["rows"] for t in trials]
        calls = [t[rule]["correct"] - t[base]["correct"] for t in trials]
        result[name] = dict(rows=span(rows), correct=span(calls),
                            declines=sum(n < 0 for n in calls))
        if rule == study.current:
            changes = [t["vs_" + base] for t in trials]
            for field in ("swaps", "displaced", "replacements", "gained", "lost"):
                result[name][field] = span([x[field] for x in changes])
            if study.track_order:
                for field in ORDER_FIELDS:
                    result[name][field] = span([x[field] for x in changes])
                result[name]["ordered_same"] = sum(x["moved"] == 0 for x in changes)
            # Equal row counts can hide substitutions. Compare selected IDs.
            result[name]["identical"] = sum(x["swaps"] == 0 for x in changes)
            result[name]["paired_counts"] = Counter(f"{r},{c}" for r, c in zip(rows, calls))
    # The two differences must refer to the same tie order and fixed mask.
    result["joint"] = Counter()
    for trial in trials:
        baseline = trial["score"]["correct"]
        previous = trial[study.previous]["correct"] - baseline
        current = trial[study.current]["correct"] - baseline
        result["joint"][f"{previous},{current}"] += 1
    return result


def sensitivity(batches, *, study=BF31):
    """Aggregate each shared tie order across works before taking ranges."""
    trials = {name: [compare(batch, seed, study=study) for seed in range(100)]
              for name, batch in batches.items()}
    pooled = [{field: totals(t[field] for t in sample) for field in study.fields}
              for sample in zip(*trials.values())]

    def by_work(field):
        counts = {k: totals(t[field] for t in work) for k, work in trials.items()}
        return {k: v for k, v in counts.items() if v}

    return dict(pooled=ranges(pooled, study=study),
                works={k: ranges(t, study=study) for k, t in trials.items()},
                incoming_errors=by_work("errors"), correct_exit_scores=by_work("correct_exit_scores"))


def panel(groups, *, study=BF31):
    works = {name: {arm: compare(g[arm], study=study) for arm in ARMS}
             for name, g in groups.items()}
    fields = (*study.fields, "errors", "correct_exit_scores", "counts")
    fixed = {arm: {field: totals(w[arm][field] for w in works.values())
                   for field in fields} for arm in ARMS}
    present = {k: g["present"] for k, g in groups.items()}
    global_queue = combine(present.values())
    fixed["global_twenty"] = compare(global_queue, study=study)
    absent = combine(g["missing_work"] for g in groups.values())
    fixed["missing_work"] = compare(absent, study=study)
    ties = dict(present=sensitivity(present, study=study),
                mixed=sensitivity({k: g["mixed"] for k, g in groups.items()}, study=study),
                global_twenty=sensitivity({"global": global_queue}, study=study))
    return dict(fixed=fixed, ties=ties, works=works)


def searches(panels, control):
    groups, offset = {}, 0
    for name, source in panels.items():
        groups[name], _ = search(name, source, control, offset)
        offset += len(source.centers)
    return groups


def check(report, expected):
    """Check the fixed baselines through five points and the unrestricted default."""
    prior = ("tie", "one", "two", "three", "four", "five")
    for arm, values in expected.items():
        r = report["fixed"][arm]
        observed = (r["counts"]["available"], r["counts"]["reviews"], r["score"]["correct"],
                    *(r[k]["rows"] for k in ("score", *prior)),
                    r["default"]["correct"], r["default"]["rows"])
        changed = any(r[k]["correct"] != r["score"]["correct"] for k in prior)
        if observed != values or changed:
            raise ValueError(f"Earlier {arm} result changed")


def evaluate(folder, study):
    panels, control, _ = load(folder)
    groups = searches(panels, control)
    new = panel({k: groups[k] for k in NEW}, study=study)
    related = panel({k: groups[k] for k in LATER}, study=study)
    earlier, xi = load_panels(folder)
    if tuple(earlier) != REGISTER_ORDER:
        raise ValueError("BF-23 register changed")
    development = panel(searches(earlier, xi), study=study)
    # Available, reviews, score correct, rows (score through five), default correct and rows.
    check(new, dict(present=(728, 131, 122, 67, 69, 72, 75, 79, 81, 83, 122, 85),
                    mixed=(499, 122, 103, 78, 78, 78, 79, 79, 80, 80, 102, 80),
                    global_twenty=(728, 20, 20, 10, 10, 14, 15, 16, 18, 18, 20, 20),
                    missing_row=(251, 101, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
                    missing_work=(74, 20, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)))
    check(related, dict(present=(256, 50, 46, 22, 22, 25, 26, 29, 30, 31, 46, 32),
                        mixed=(151, 47, 40, 30, 30, 32, 32, 32, 32, 32, 40, 32),
                        global_twenty=(256, 20, 20, 10, 10, 12, 15, 16, 17, 17, 20, 20),
                        missing_row=(68, 33, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
                        missing_work=(41, 20, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)))
    check(development, dict(present=(996, 154, 151, 81, 81, 91, 102, 104, 107, 109, 151, 109),
                            mixed=(699, 150, 134, 96, 103, 104, 111, 111, 113, 113, 134, 113),
                            global_twenty=(996, 20, 20, 10, 12, 16, 19, 19, 20, 20, 20, 20),
                            missing_row=(327, 117, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0),
                            missing_work=(121, 20, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)))
    mixed = new["ties"]["mixed"]["pooled"]
    if (mixed["five"]["declines"] != 83 or mixed["five"]["correct"] != [-2, 0]
            or mixed["five"]["rows"] != [0, 2] or mixed["four"]["declines"] != 83):
        raise ValueError("BF-30 mixed tie results changed")
    return new, related, development


def run(folder):
    new, related, development = evaluate(folder, BF31)
    mixed = new["ties"]["mixed"]["pooled"]
    main = new["fixed"]["present"]["six"]
    counts = new["fixed"]["mixed"]
    loss = counts["six"]["correct"] < counts["five"]["correct"]
    return dict(present_prediction=main["rows"] > 83 and main["correct"] >= 122,
                mixed_prediction=loss or mixed["vs_five"]["declines"] > 0,
                new=new, related=related, development=development)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with BF-24 and BF-23 displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
