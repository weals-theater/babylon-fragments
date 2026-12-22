"""BF-07. Compare two fixed leads on the verified BF-06 snapshots."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path

import gilgamesh_lines as bf06


def audit_labels(edition):
    library = {m["id"] for m in edition["manuscripts"] if m["type"] == "Library"}
    labels = [m["labels"] for line in edition["lines"] for v in line["variants"]
              for m in v["manuscripts"] if m["manuscriptId"] in library]
    columns = {"i", "ii", "iii", "iv", "v", "vi"}
    return dict(records=len(labels), empty=labels.count([]),
                column_only=sum(len(x) == 1 and x[0] in columns for x in labels))


def control_rows(edition, controls):
    """Recover display positions for the frozen, already-cleaned control set."""
    expected, _ = bf06.wrong_works(edition, controls)
    rows = []
    for passage in bf06.retained_passages(edition, controls):
        for offset, tokens in enumerate(passage["lines"]):
            features = bf06.features([s or "?" for s in tokens])
            if len(features) >= 2:
                key = (passage["chapter"], passage["start"] + offset)
                rows.append((key, features))
    if [f for _, f in rows] != expected:
        raise ValueError("Control pool differs from BF-06")
    return rows


def choose(query, pool, margin):
    """Return the row only if it clears both absolute and relative cutoffs."""
    scores = bf06.compare(query, [features for _, features in pool])
    best = Counter()
    for (row, _), score in zip(pool, scores):
        best[row] = max(score, best[row])
    ranked = best.most_common(2)
    if not ranked:
        return None
    row, first = ranked[0]
    second = ranked[1][1] if len(ranked) > 1 else 0
    if first >= 2 and first - second >= margin:
        return row
    return None


def evaluate(readings, controls, margin):
    counts = Counter(dict.fromkeys(
        ("n", "correct", "wrong", "abstain", "absent_alert", "other_alert"), 0))
    by_family = defaultdict(Counter)
    rows = set()
    for group, target, query in readings:
        pool = [(r, f) for g, r, f in readings if g != group]
        if not any(r == target for r, _ in pool):
            continue
        rows.add(target)
        result = choose(query, pool, margin)
        label = "abstain" if result is None else "correct" if result == target else "wrong"
        counts[label] += 1
        counts["n"] += 1
        by_family[group][label] += 1
        by_family[group]["n"] += 1
        absent = [(r, f) for r, f in pool if r != target]
        counts["absent_alert"] += int(choose(query, absent, margin) is not None)
        counts["other_alert"] += int(choose(query, controls, margin) is not None)
    counts["rows"] = len(rows)
    counts["families"] = len(by_family)
    return counts, by_family


def run(edition, controls):
    readings, _ = bf06.prepare(edition)
    other = control_rows(edition, controls)
    baseline, before = evaluate(readings, other, 1)
    expected = (86, 42, 6, 17, 17, 37)
    if tuple(baseline[k] for k in ("n", "rows", "families", "correct", "wrong",
                                   "absent_alert")) != expected:
        raise ValueError("BF-06 baseline failed to reproduce")
    strict, after = evaluate(readings, other, 2)
    losses = sorted((a["n"], a["correct"] - after[g]["correct"],
                     a["wrong"] - after[g]["wrong"]) for g, a in before.items())
    return dict(labels=audit_labels(edition),
                control_rows=len({k for k, _ in other}),
                margin_1=baseline, margin_2=strict,
                family_n_correct_lost_wrong_removed=losses)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edition", type=Path)
    parser.add_argument("controls", type=Path)
    args = parser.parse_args()
    print(json.dumps(run(bf06.read_snapshot(args.edition, bf06.EDITION),
                         bf06.read_snapshot(args.controls, bf06.CONTROLS)), indent=2))
