"""BF-25. How much line coverage can change inside confirmed score ties?"""
import argparse
from hashlib import sha256
import json
from pathlib import Path

from batch_transfer import ARMS, NEW, LATER, combine, load, search, totals
from match import order_batch
from top_twenty import BUDGET, REGISTER_ORDER
from two_sided_context import load_panels

METHODS = ("score", "default", "tie", "reset")


def defer_ties(ranked, *, reset=False):
    """Mark repeats in baseline order, then stably sort within confirmed scores."""
    seen = set()
    marked = []
    for hit in ranked:
        if not hit["confirmed"]:
            break
        key = (hit["work"], hit["row"])
        if reset:
            key += (hit["score"],)
        marked.append(((-hit["score"], key in seen), hit))
        seen.add(key)
    marked.sort(key=lambda pair: pair[0])
    return [hit for _, hit in marked] + ranked[len(marked):]


def split_tie(ranked, budget):
    """Only a confirmed score group spanning the cutoff can alter membership."""
    return (0 < budget < len(ranked) and ranked[budget]["confirmed"]
            and ranked[budget - 1]["score"] == ranked[budget]["score"])


def ceiling(ranked, correct, budget=BUDGET):
    """Evaluator only. Count the most distinct correct rows any legal tie can show."""
    def rows(items):
        return {correct[h["id"]] for h in items if h["id"] in correct}

    if not split_tie(ranked, budget):
        return len(rows(ranked[:budget]))
    score = ranked[budget]["score"]
    left, right = budget - 1, budget + 1
    while left and ranked[left - 1]["score"] == score:
        left -= 1
    while (right < len(ranked) and ranked[right]["confirmed"]
           and ranked[right]["score"] == score):
        right += 1
    fixed = rows(ranked[:left])
    extra = rows(ranked[left:right]) - fixed
    return len(fixed) + min(budget - left, len(extra))


def orders(hits):
    base = order_batch(hits, diversity=False)
    ranked = dict(score=base, default=order_batch(hits), tie=defer_ties(base),
                  reset=defer_ties(base, reset=True))
    ids = {h["id"] for h in base}
    if len(ids) != len(hits):
        raise ValueError("Duplicate query ID in study queue")
    split = sum(h["confirmed"] for h in base)
    for name, queue in ranked.items():
        if len(queue) != len(base) or {h["id"] for h in queue} != ids or queue[split:] != base[split:]:
            raise ValueError("Suggestions or unconfirmed suffix changed")
        if name in ("tie", "reset") and any(a["score"] != b["score"] for a, b in zip(base, queue)):
            raise ValueError("A repeat crossed a score boundary")
    return ranked


def compare(batch, seed=None):
    hits, correct = batch.hits, batch.correct
    if seed is not None:
        prefix = f"BF23:{seed}:".encode("ascii")

        def alternate(key):
            return sha256(prefix + bytes.fromhex(key)).hexdigest()

        hits = [dict(h, id=alternate(h["id"])) for h in hits]
        correct = {alternate(k): row for k, row in correct.items()}

    ranked = orders(hits)
    selected = {name: [correct[h["id"]] for h in queue[:BUDGET] if h["id"] in correct]
                for name, queue in ranked.items()}
    before = set(selected["score"])
    default_gains = set(selected["default"]) - before
    limit = ceiling(ranked["score"], correct)
    summary = dict(available=len(hits), recoverable=len(correct), reviews=min(BUDGET, len(hits)),
                   ceiling=limit, cuts=int(split_tie(ranked["score"], BUDGET)))
    for name, calls in selected.items():
        rows = set(calls)
        if name != "default" and len(rows) > limit:
            raise ValueError("Fixed-score coverage exceeds the boundary maximum")
        summary[name] = dict(correct=len(calls), rows=len(rows), gained=len(rows - before),
                             lost=len(before - rows), shared=len(rows & default_gains))
    return summary


def pool(reports):
    """Sum disjoint works after applying each work's review budget."""
    records = list(reports)
    result = {k: sum(r[k] for r in records)
              for k in ("available", "recoverable", "reviews", "ceiling", "cuts")}
    result.update({name: totals(r[name] for r in records) for name in METHODS})
    return result


def sensitivity(batches):
    paired = [pool(compare(batch, seed) for batch in batches) for seed in range(100)]
    stats = {}
    for name in METHODS[1:]:
        changes = {}
        for key in ("rows", "correct"):
            values = [p[name][key] - p["score"][key] for p in paired]
            changes[key] = [min(values), max(values)]
            if key == "correct":
                changes["declines"] = sum(x < 0 for x in values)
        stats[name] = changes
    return stats


def panel(groups):
    works = {k: {a: compare(g[a]) for a in ARMS} for k, g in groups.items()}
    fixed = {a: pool(w[a] for w in works.values()) for a in ARMS}
    present = [g["present"] for g in groups.values()]
    global_queue = combine(present)
    fixed["global_twenty"] = compare(global_queue)
    fixed["missing_work"] = compare(combine(g["missing_work"] for g in groups.values()))
    ties = dict(present=sensitivity(present), mixed=sensitivity([g["mixed"] for g in groups.values()]),
                global_twenty=sensitivity([global_queue]))
    return dict(fixed=fixed, ties=ties, works=works)


def searches(panels, control):
    groups = {}
    offset = 0
    for name, source in panels.items():
        groups[name], _ = search(name, source, control, offset)
        offset += len(source.centers)
    return groups


def check(results, expected):
    for arm, counts in zip((*ARMS, "global_twenty", "missing_work"), expected):
        r = results["fixed"][arm]
        actual = (r["available"], r["reviews"], r["score"]["correct"], r["score"]["rows"],
                  r["default"]["correct"], r["default"]["rows"])
        if actual != counts:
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
    check(new, [(728, 131, 122, 67, 122, 85), (499, 122, 103, 78, 102, 80),
                (251, 101, 0, 0, 0, 0), (728, 20, 20, 10, 20, 20), (74, 20, 0, 0, 0, 0)])
    check(related, [(256, 50, 46, 22, 46, 32), (151, 47, 40, 30, 40, 32),
                    (68, 33, 0, 0, 0, 0), (256, 20, 20, 10, 20, 20), (41, 20, 0, 0, 0, 0)])
    check(development, [(996, 154, 151, 81, 151, 109), (699, 150, 134, 96, 134, 113),
                        (327, 117, 0, 0, 0, 0), (996, 20, 20, 10, 20, 20), (121, 20, 0, 0, 0, 0)])
    main, mixed = (new["fixed"][key]["tie"] for key in ("present", "mixed"))
    return dict(full_retention=main["rows"] >= 85 and main["correct"] >= 122,
                prediction_met=67 < main["rows"] < 85 and main["correct"] >= 122
                and mixed["correct"] >= 103, new=new, related=related, development=development)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with BF-24 and BF-23 displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
