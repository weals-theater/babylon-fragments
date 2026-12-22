"""Check unique match.py winners for a pair confined to the winning row."""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from difflib import SequenceMatcher
import json
from pathlib import Path
from typing import Optional

import match
from pair_support import DIGESTS, check_split
from tablet_readings import features, prepare, read_snapshot
from xi_split import collect


@dataclass(frozen=True)
class Decision:
    row: Optional[int] = None
    score: int = 0
    # One sorted tuple per winning reading. No signs or catalogue IDs.
    row_counts: tuple = ()

    @property
    def kept(self):
        return any(1 in counts for counts in self.row_counts)


def decide(query, pool):
    """Use opaque reading IDs for ranking. Only then inspect row membership."""
    candidates = {i: [" ".join(tokens)] for i, (_, tokens) in enumerate(pool)}
    hits = match.rank([" ".join(query)], candidates, minimum=2)
    if not hits:
        return Decision()
    score = hits[0]["score"]
    best = [h for h in hits if h["score"] == score]
    winners = {pool[h["id"]][0] for h in best}
    if len(winners) != 1:
        return Decision(score=score)

    # A reading below the cutoff can still repeat a winning pair.
    rows = defaultdict(set)
    for row, tokens in pool:
        for pair in features(tokens):
            rows[pair].add(row)
    counts = []
    for hit in best:
        shared = (tuple(e["pair"]) for e in hit["evidence"])
        counts.append(tuple(sorted(len(rows[pair]) for pair in shared)))
    return Decision(winners.pop(), score, tuple(counts))


def describe(query, pool, winner):
    """Structural diagnostics only, including the best other row below cutoff."""
    visible = features(query)
    other = 0
    runs = []
    for row, tokens in pool:
        score = len(visible & features(tokens))
        if row != winner.row:
            other = max(other, score)
        elif score == winner.score:
            # Different boundary markers on the two sides can never match.
            target = [None if sign == "?" else sign for sign in tokens]
            matcher = SequenceMatcher(None, query, target, autojunk=False)
            runs.append(matcher.find_longest_match().size)
    return dict(reference_rows=len({row for row, _ in pool}), score=winner.score,
                next_row_score=other, row_counts=winner.row_counts, longest_runs=runs)


def tally(counts, decision, target=None):
    """The absent controls have no target, even if row numbers coincide."""
    counts["queries"] += 1
    if decision.row is None:
        counts["tie" if decision.score else "below"] += 1
        return
    label = "correct" if decision.row == target else "wrong"
    removed = not decision.kept
    counts[label] += 1
    counts[label + "_removed"] += removed
    if decision.score == 2:
        counts[label + "_at_two"] += 1
        counts[label + "_at_two_removed"] += removed


def evaluate(readings, controls):
    """Use the same XI queries in all three arms, in original input order."""
    totals = defaultdict(Counter)
    groups = defaultdict(lambda: defaultdict(Counter))
    tested = set()
    examples = {}
    for q in readings:
        origin = q.family[0]
        pool = [(r.row, r.tokens) for r in readings if r.family[0] != origin]
        if not any(row == q.row for row, _ in pool):
            continue
        tested.add(q.row)
        absent = [(row, tokens) for row, tokens in pool if row != q.row]
        for arm, refs, target in (("present", pool, q.row),
                                  ("missing_row", absent, None),
                                  ("missing_work", controls, None)):
            decision = decide(q.tokens, refs)
            tally(totals[arm], decision, target)
            tally(groups[origin][arm], decision, target)
            if arm == "missing_row" and decision.row is not None:
                key = "kept" if decision.kept else "removed"
                if key not in examples:
                    examples[key] = describe(q.tokens, refs, decision)
    return dict(query_rows=len(tested), totals=totals, by_provenance=groups,
                first_missing_row_alerts=examples)


def check_baseline(result):
    totals = result["totals"]
    present = totals["present"]
    if (result["query_rows"] != 42 or present["queries"] != 106
            or (present["correct"], present["wrong"]) != (57, 7)
            or totals["missing_row"]["wrong"] != 18
            or totals["missing_work"]["wrong"] != 16):
        raise ValueError("BF-10 panel or baseline did not reproduce")


def run(folder):
    xi, ishtar = [read_snapshot(folder / (name + ".json"), DIGESTS[name])
                  for name in ("XI", "ishtar")]
    check_split([xi, ishtar])
    data, audit = collect(xi)
    strict = [r for r in data if not r.spanning]
    refs, control_audit = prepare(ishtar, keep_tokens=True, skip_omitted=True)
    result = evaluate(strict, [(row, tokens) for _, row, tokens in refs])
    check_baseline(result)
    return dict(xi_audit=audit, eligible_before_break_screen=len(data),
                eligible=len(strict), ishtar_audit=control_audit, **result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with XI.json and ishtar.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2, ensure_ascii=False))
