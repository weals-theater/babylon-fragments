"""BF-18. Trace the XII review misses without exporting text or identifiers."""
import argparse
from collections import Counter
from difflib import SequenceMatcher
import json
from pathlib import Path

import match
import match_review
from pair_support import DIGESTS, check_split
from tablet_readings import features, prepare, read_snapshot
from weak_pair_veto import decide
from withdrawal_across_works import screen

FIELDS = ("correct", "wrong", "missing", "induced", "work")
VARIANTS = ("retained", "planned", "no_score", "no_coverage", "no_separation", "overlap_only")


def variants(check):
    """Relax one condition at a time, without changing the search."""
    if not check or not check.supports:
        return set()
    two = check.score == 2
    rules = dict(retained=True, planned=check.flagged,
                 no_score=check.low_coverage and check.overlapping,
                 no_coverage=two and check.overlapping,
                 no_separation=two and check.low_coverage,
                 overlap_only=check.overlapping)
    return {key for key, applies in rules.items() if applies}


def search(tokens, pool):
    """Compare actual CLI annotations with the fixed BF-17 decision."""
    query = [" ".join(tokens)]
    candidates = {i: [" ".join(t)] for i, (_, t) in enumerate(pool)}
    rows = {i: row for i, (row, _) in enumerate(pool)}
    bare = match.rank(query, candidates, minimum=1, review=False)
    marked = match.rank(query, candidates, candidate_rows=rows)
    check = match_review.profile(query, candidates, bare, rows)
    earlier = decide(tokens, pool)
    expected = "exclusive" in earlier.passed and "overlap" not in earlier.passed
    flags = [h["id"] for h in marked if "review" in h]
    if flags != [h["id"] for h in bare if expected and h["score"] == 2]:
        raise ValueError("Review annotations disagree with BF-17")
    plain = [{k: v for k, v in h.items() if k != "review"} for h in marked]
    if plain != [h for h in bare if h["score"] >= 2]:
        raise ValueError("Review changed the ranking")
    top = {rows[h["id"]] for h in bare if h["score"] == bare[0]["score"]}
    return check, top


def run_length(query, candidate):
    """Distinct boundary symbols keep a run from crossing damage on either side."""
    other = [None if t == "?" else t for t in candidate]
    return SequenceMatcher(None, query, other, autojunk=False).find_longest_match().size


def describe(query, available, removed, check, restored):
    records = []
    left = match_review.positions([" ".join(query.tokens)])
    for support in check.supports:
        candidate = available[support.key][1]
        right = match_review.positions([" ".join(candidate)])
        repeated = any(len(starts) > 1 for side in (left, right) for starts in side.values())
        records.append(dict(candidate_pairs=support.pair_count, exclusive=len(support.exclusive),
                            repeated_pairs=repeated, separate=support.separate,
                            any_disjoint=match_review.separate(left, right, left.keys() & right.keys()),
                            run=run_length(query.tokens, candidate)))
    return dict(query_pairs=check.query_pairs, score=check.score, runner=check.runner,
                supports=records, restored_top_rows=len(restored),
                target_at_top=query.row in restored,
                winner_at_top=available[check.supports[0].key][0] in restored,
                restored_target_score=max(len(features(t) & features(query.tokens)) for t in removed),
                restored_target_run=max(run_length(query.tokens, t) for t in removed))


def evaluate(readings, controls):
    counts = {name: Counter(dict.fromkeys(FIELDS, 0)) for name in VARIANTS}
    cases = []
    targets, winners, query_rows = set(), set(), set()
    queries = 0
    for q in readings:
        pool = [(r.row, r.tokens) for r in readings if r.family[0] != q.family[0]]
        removed = [t for row, t in pool if row == q.row]
        if not removed:
            continue
        queries += 1
        query_rows.add(q.row)
        available = [(row, t) for row, t in pool if row != q.row]
        present, restored = search(q.tokens, pool)
        absent, top = search(q.tokens, available)
        other, _ = search(q.tokens, controls)
        for check, field in ((present, "correct" if q.row in restored else "wrong"),
                             (absent, "missing"), (other, "work")):
            for variant in variants(check):
                counts[variant][field] += 1

        # Only the evaluator can use the removed readings to identify the two cases.
        if not absent or not absent.supports:
            continue
        exclusive = set().union(*(s.exclusive for s in absent.supports))
        if exclusive <= set().union(*(features(t) for t in removed)):
            for variant in variants(absent):
                counts[variant]["induced"] += 1
            targets.add(q.row)
            winners.update(top)
            cases.append(describe(q, available, removed, absent, restored))
    cases.sort(key=lambda case: case["score"])
    return dict(queries=queries, query_rows=len(query_rows), counts=counts,
                affected_rows=len(targets), winning_rows=len(winners), cases=cases)


def run(folder):
    xii, ishtar = [read_snapshot(folder / (k + ".json"), DIGESTS[k]) for k in ("XII", "ishtar")]
    check_split([xii, ishtar])
    readings, audit = screen(xii)
    refs, _ = prepare(ishtar, keep_tokens=True, skip_omitted=True)
    result = evaluate(readings, [(row, t) for _, row, t in refs])
    counts = result["counts"]
    if ((len(readings), len(refs), result["queries"]) != (137, 219, 37)
            or tuple(counts["retained"][k] for k in FIELDS) != (5, 7, 9, 2, 1)
            or (counts["planned"]["correct"], counts["planned"]["induced"]) != (1, 0)):
        raise ValueError("XII checkpoint changed")
    return dict(screen=audit, **result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with XII.json and ishtar.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
