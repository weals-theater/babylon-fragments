"""BF-06. Verify two local snapshots and print aggregate diagnostics only."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

from tablet_readings import (EDITION, family, features, literal, prepare,
                             read_snapshot)

CONTROLS = "3dfcc07a396a0c35f89cc03fd3db8f00ced8b4c48dc1857e9a35e03965317211"


def retained_passages(edition, controls):
    """Exclude every linked witness or group before constructing either control pool."""
    exclude = {".".join(filter(None, (n["prefix"], n["number"], n["suffix"])))
               for n in (m["museumNumber"] for m in edition["manuscripts"])}
    return [p for p in controls["passages"]
            if not exclude.intersection((p["witness"], p["group"]))]


def wrong_works(edition, controls):
    retained = retained_passages(edition, controls)
    pool = [features([s or "?" for s in line]) for p in retained for line in p["lines"]]
    return [f for f in pool if len(f) >= 2], dict(
        passages=len(retained), works=len({p["chapter"] for p in retained}),
        total_lines=len(pool))


def compare(query, candidates):
    """No IDs, row numbers, metadata or ground truth in the scorer."""
    return [len(query & candidate) for candidate in candidates]


def top_rows(rows, scores, minimum):
    best = max(scores, default=0)
    if best < minimum:
        return set()
    return {row for row, score in zip(rows, scores) if score == best}


def evaluate(readings, other, minimum):
    stats = Counter({k: 0 for k in (
        "n", "correct", "wrong", "tie", "tie_includes_target", "below",
        "absent_unique", "absent_tie", "absent_below", "correct_then_alert",
        "correct_then_abstain", "tie_then_alert", "wrong_then_alert", "other_any")})
    groups = defaultdict(Counter)
    covered = set()
    for group, target, query in readings:
        pool = [(r, f) for g, r, f in readings if g != group]
        if not any(r == target for r, _ in pool):
            continue
        covered.add(target)
        stats["n"] += 1
        groups[group]["n"] += 1
        winners = top_rows([r for r, _ in pool],
                           compare(query, [f for _, f in pool]), minimum)
        negative = [(r, f) for r, f in pool if r != target]
        absent = top_rows([r for r, _ in negative],
                          compare(query, [f for _, f in negative]), minimum)
        if winners == {target}:
            stats["correct"] += 1
            groups[group]["correct"] += 1
            stats["correct_then_alert" if len(absent) == 1
                  else "correct_then_abstain"] += 1
        elif len(winners) > 1:
            stats["tie"] += 1
            stats["tie_includes_target"] += int(target in winners)
        else:
            stats["wrong" if winners else "below"] += 1
        if len(absent) == 1:
            stats["absent_unique"] += 1
            if len(winners) > 1:
                stats["tie_then_alert"] += 1
            elif winners and winners != {target}:
                stats["wrong_then_alert"] += 1
        else:
            stats["absent_tie" if absent else "absent_below"] += 1
        if minimum == 2 and max(compare(query, other), default=0) >= minimum:
            stats["other_any"] += 1
    if minimum != 2:
        del stats["other_any"]
    stats["tested_rows"] = len(covered)
    stats["families_with_queries"] = len(groups)
    stats["correct_fraction_by_family"] = sorted(
        f"{g['correct']}/{g['n']}" for g in groups.values())
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edition", type=Path)
    parser.add_argument("controls", type=Path)
    args = parser.parse_args()
    edition = read_snapshot(args.edition, EDITION)
    readings, audit = prepare(edition)
    other, controls = wrong_works(edition, read_snapshot(args.controls, CONTROLS))
    controls["eligible_lines"] = len(other)
    controls["distinct_pair_sets"] = len(set(other))
    print(json.dumps({"audit": audit, "controls": controls,
                      "minimum_2": evaluate(readings, other, 2),
                      "minimum_3": evaluate(readings, other, 3)}, indent=2))


if __name__ == "__main__":
    main()
