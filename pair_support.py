"""BF-09. Check whether unique pair-count winners reuse a sign position."""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import combinations
import json
from pathlib import Path
from typing import Optional

import gilgamesh_lines as bf06
from match import rank

DIGESTS = {
    "XI": "e518fae2b45e8133ea44129ee48592c07febee5125e7645280e297b6bcf13924",
    "XII": bf06.EDITION,
    "ishtar": "6a8e0e96b70f786c89ca5d83bd72f50cac5cd8efa0490685f4d92a6123294055",
}


def positions(tokens):
    """Start offsets for each literal pair within one reading."""
    starts = defaultdict(list)
    for i, pair in enumerate(zip(tokens, tokens[1:])):
        if "?" not in pair:
            starts[pair].append(i)
    return starts


def disjoint(query, candidate):
    """The same two types must have disjoint occurrences on each side."""
    left, right = positions(query), positions(candidate)
    for a, b in combinations(left.keys() & right.keys(), 2):
        if all(any(abs(i - j) >= 2 for i in side[a] for j in side[b])
               for side in (left, right)):
            return True
    return False


def four_sign_runs(tokens):
    """Diagnostic only. One continuous run can supply two disjoint pairs."""
    return {tuple(tokens[i:i + 4]) for i in range(len(tokens) - 3)
            if "?" not in tokens[i:i + 4] and tokens[i:i + 2] != tokens[i + 2:i + 4]}


@dataclass(frozen=True)
class Decision:
    row: Optional[int] = None
    score: int = 0
    supported: bool = False
    shared_run: bool = False


def choose(query, pool):
    """Rank individual readings using opaque IDs, then check location ties."""
    candidates = {i: [" ".join(tokens)] for i, (_, tokens) in enumerate(pool)}
    hits = rank([" ".join(query)], candidates, minimum=2)
    if not hits:
        return Decision()
    score = hits[0]["score"]
    best = [pool[h["id"]] for h in hits if h["score"] == score]
    rows = {row for row, _ in best}
    if len(rows) != 1:
        return Decision(score=score)
    supported = any(disjoint(query, tokens) for _, tokens in best)
    runs = four_sign_runs(query)
    shared_run = any(runs & four_sign_runs(tokens) for _, tokens in best)
    return Decision(rows.pop(), score, supported, shared_run)


def tally(counts, decision, target=None):
    """No target means the whole target row or work is missing."""
    if decision.score < 2:
        counts["below"] += 1
        return
    counts["any"] += 1
    counts["any_minimum_3"] += decision.score >= 3
    if decision.row is None:
        counts["ties"] += 1
        return
    label = "correct" if decision.row == target else "wrong"
    counts[label] += 1
    counts[label + "_kept"] += decision.supported
    counts[label + "_minimum_3"] += decision.score >= 3
    counts[label + "_at_2_kept"] += decision.score == 2 and decision.supported
    counts[label + "_shared_run"] += decision.shared_run


def evaluate(readings, other):
    controls = [(row, tokens) for _, row, tokens in other]
    present, absent, missing = Counter(), Counter(), Counter()
    groups = defaultdict(Counter)
    tested = set()
    for group, target, query in readings:
        pool = [(row, tokens) for g, row, tokens in readings if g != group]
        if not any(row == target for row, _ in pool):
            continue
        tested.add(target)
        groups[group]["n"] += 1
        winner = choose(query, pool)
        tally(present, winner, target)
        tally(groups[group], winner, target)
        tally(absent, choose(query, [(r, t) for r, t in pool if r != target]))
        tally(missing, choose(query, controls))

    fields = ("n", "correct", "correct_kept", "wrong", "wrong_kept")
    families = sorted(tuple(c[k] for k in fields) for c in groups.values())
    return dict(queries=sum(c["n"] for c in groups.values()), rows=len(tested),
                present=present, missing_row=absent, missing_work=missing,
                families=[dict(zip(fields, row)) for row in families])


def check_split(editions):
    """Fail closed on repeated Library museum stems across the fixed displays."""
    seen = set()
    for edition in editions:
        for m in edition["manuscripts"]:
            if m["type"] != "Library":
                continue
            number = m["museumNumber"]
            stem = number["prefix"], number["number"]
            if not number["number"] or stem in seen:
                raise ValueError("Recheck missing or repeated museum stems")
            seen.add(stem)


def check_xii(result):
    present = result["present"]
    counts = (result["queries"], present["correct"], present["wrong"],
              result["missing_row"]["wrong"])
    if counts != (86, 17, 17, 37):
        raise ValueError("BF-06 baseline failed to reproduce")


def run(folder):
    editions = {name: bf06.read_snapshot(folder / (name + ".json"), digest)
                for name, digest in DIGESTS.items()}
    check_split(editions.values())
    prepared = {key: bf06.prepare(e, keep_tokens=True, skip_omitted=True)
                for key, e in editions.items()}
    results = {}
    for key, control in (("XII", "ishtar"), ("XI", "ishtar"), ("ishtar", "XI")):
        readings, audit = prepared[key]
        results[key] = dict(audit=audit, control=control,
                            **evaluate(readings, prepared[control][0]))
        if key == "XII":
            check_xii(results[key])
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with XI.json, XII.json, ishtar.json")
    args = parser.parse_args()
    print(json.dumps(run(args.folder), indent=2))
