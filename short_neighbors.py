"""BF-20. Admit one-pair lines as context only, keeping central searches fixed."""
import argparse
from collections import Counter
from dataclasses import dataclass
import json
from pathlib import Path

from neighbor_context import FIELDS, compare, neighbors, search, verdict, window
from pair_support import DIGESTS, check_split
from tablet_readings import features, read_snapshot
from withdrawal_across_works import provenance, screen
from xi_split import collect


@dataclass(frozen=True)
class Panel:
    centers: list
    context: dict
    links: dict

    def short_counts(self):
        short = {k for k, r in self.context.items() if len(features(r.tokens)) == 1}
        linked = {k for r in self.centers for k in self.links[r.key] if k in short}
        return dict(single_pair=len(short), beside_center=len(linked))

    def outside(self, family, removed=None):
        return {k: r for k, r in self.context.items()
                if r.family != family and r.row != removed}


def prepare(edition, *, control=False, exclude=()):
    if control:  # The earlier Ištar control alone keeps spanning centers.
        centers, _ = collect(edition, exclude=exclude, group=provenance)
    else:
        centers, _ = screen(edition, exclude=exclude)
    expanded, _ = collect(edition, exclude=exclude, group=provenance, minimum_pairs=1)
    context = {r.key: r for r in expanded if not r.spanning}
    return Panel(centers, context, neighbors(edition, expanded))


def support(query, candidates, links, available):
    scores = [compare(query, window(r, links, available)) for r in candidates]
    return dict(shared=scores, decision=verdict(scores, 1))


def tie(query, present, missing, target, links, outside):
    wrong = missing.qualified[0].row
    if {r.row for r in present.top} != {target, wrong} or present.score != missing.score:
        raise ValueError("Restored tie changed")

    def side(row):
        return support(query, [r for r in present.top if r.row == row], links, outside)

    answer, rival = side(target), side(wrong)
    decisions = answer["decision"], rival["decision"]
    outcome = "unresolved"
    if set(decisions) == {"supported", "rejected"}:
        outcome = "answer" if decisions[0] == "supported" else "rival"
    return dict(score=missing.score, restored_answer=answer, restored_rival=rival, tie=outcome)


def evaluate(panel, control):
    cases = []
    transitions = {k: Counter() for k in FIELDS}
    queries = []
    for q in panel.centers:
        pool = [r for r in panel.centers if r.family != q.family]
        removed = [r for r in pool if r.row == q.row]
        if not removed:
            continue
        queries.append(q)
        query = window(q, panel.links, panel.context)
        strict = tuple(s if s and len(s) >= 2 else None for s in query)
        outside = panel.outside(q.family)
        available = panel.outside(q.family, q.row)
        present = search(q.tokens, pool, panel.links)
        missing = search(q.tokens, [r for r in pool if r.row != q.row], panel.links)
        other = search(q.tokens, control.centers, control.links)

        # The removed text labels outcomes only. The ranker sees centers alone.
        restored = set().union(*(features(r.tokens) for r in removed))
        induced = bool(missing.exclusive) and missing.exclusive <= restored
        correct = bool(present.qualified) and present.qualified[0].row == q.row
        for field, hit, links, refs in (
                ("correct" if correct else "wrong", present, panel.links, outside),
                ("missing_row", missing, panel.links, available),
                ("missing_work", other, control.links, control.context)):
            if not hit.qualified:
                continue
            # BF-19 search windows contain only neighbors in the central pool.
            before = verdict([compare(strict, w) for w in hit.windows], 1)
            after = support(query, hit.qualified, links, refs)
            change = before + "_to_" + after["decision"]
            transitions[field][change] += 1
            if field == "missing_row" and induced:
                transitions["induced"][change] += 1
                case = tie(query, present, missing, q.row, links, outside)
                cases.append(dict(missing=after, **case))
    return dict(queries=len(queries), rows=len({q.row for q in queries}),
                transitions=transitions, cases=sorted(cases, key=lambda c: c["score"]))


def run(folder):
    editions = [read_snapshot(folder / (k + ".json"), DIGESTS[k]) for k in ("XII", "ishtar")]
    check_split(editions)
    panel, control = prepare(editions[0]), prepare(editions[1], control=True)
    result = evaluate(panel, control)
    sample = len(panel.centers), len(control.centers), result["queries"], result["rows"]
    if sample != (137, 219, 37, 18):
        raise ValueError("XII sample changed")
    # BF-19 one-pair agreement counts in FIELDS order.
    expected = [(1, 0, 4), (2, 3, 2), (2, 3, 4), (0, 0, 2), (0, 1, 0)]
    statuses = ("supported", "rejected", "unknown")
    after = {}
    for field, fixed in zip(FIELDS, expected):
        old, new = Counter(), Counter(dict.fromkeys(statuses, 0))
        for transition, count in result["transitions"][field].items():
            a, b = transition.split("_to_")
            old[a] += count
            new[b] += count
        if tuple(old[k] for k in statuses) != fixed or new["supported"] < old["supported"]:
            raise ValueError("BF-19 comparison changed")
        after[field] = new
    passed = after["correct"]["rejected"] == 0 and after["induced"]["rejected"] == 1
    return dict(**result, short_XII=panel.short_counts(), short_control=control.short_counts(),
                expanded=after, prediction_met=passed)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory containing XII.json and ishtar.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
