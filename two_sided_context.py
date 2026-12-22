"""BF-21. Require both numbered neighbors to support the same winning reading."""
import argparse
from collections import Counter
import json
from pathlib import Path

from false_alert_cost import EXPECTED
from neighbor_context import FIELDS, compare, search, window
from pair_support import DIGESTS, check_split
from short_neighbors import prepare
from tablet_readings import features, read_snapshot
from withdrawal_across_works import INPUTS

METRICS = ("baseline", "either", "both", "complete", "complete_either", "complete_both",
           "full_failure", "partial_mismatch", "unknown", "either_two", "both_two", "reversed")


def confirmed(scores, minimum=1):
    """Both matches must belong to one copy. None means no comparison."""
    return any(a is not None and b is not None and min(a, b) >= minimum
               for a, b in scores)


def classify(query, windows):
    """Score the fixed winner, keeping missing evidence separate from zero."""
    if not windows:
        return {}
    scores = [compare(query, w) for w in windows]
    reverse = [compare(query, w[::-1]) for w in windows]
    best = max((n for pair in scores for n in pair if n is not None), default=0)
    both = confirmed(scores)
    complete = all(None not in pair for pair in scores)
    # An incomplete copy with no observed mismatch might still pass.
    incomplete_loss = not both and not complete
    each_fails = all(0 in pair for pair in scores)
    return dict(baseline=1, either=best >= 1, both=both, complete=complete,
                complete_either=complete and best >= 1, complete_both=complete and both,
                full_failure=complete and not both,
                partial_mismatch=incomplete_loss and each_fails,
                unknown=incomplete_loss and not each_fails,
                either_two=best >= 2, both_two=confirmed(scores, 2), reversed=confirmed(reverse))


def context_counts(query, hit, links, available):
    """Use the extended neighbor pool only after scoring the central lines."""
    return classify(query, [window(r, links, available) for r in hit.qualified])


def blank():
    return {field: Counter(dict.fromkeys(METRICS, 0)) for field in FIELDS}


def evaluate(panel, control):
    counts = blank()
    paired = Counter(opportunities=0, either=0, both=0)
    queries = []
    for q in panel.centers:
        pool = [r for r in panel.centers if r.family != q.family]
        removed = [r for r in pool if r.row == q.row]
        if not removed:
            continue
        queries.append(q)
        query = window(q, panel.links, panel.context)
        present = search(q.tokens, pool, panel.links)
        missing = search(q.tokens, [r for r in pool if r.row != q.row], panel.links)
        other = search(q.tokens, control.centers, control.links)
        original = context_counts(query, present, panel.links, panel.outside(q.family))
        absent = context_counts(query, missing, panel.links, panel.outside(q.family, q.row))
        foreign = context_counts(query, other, control.links, control.context)

        # Identify induced alerts and correct calls only after all decisions.
        correct = bool(present.qualified) and present.qualified[0].row == q.row
        counts["correct" if correct else "wrong"].update(original)
        counts["missing_row"].update(absent)
        counts["missing_work"].update(foreign)
        restored = set().union(*(features(r.tokens) for r in removed))
        if missing.exclusive and missing.exclusive <= restored:
            counts["induced"].update(absent)
            if correct:
                paired["opportunities"] += 1
                for rule in ("either", "both"):
                    paired[rule] += original[rule] and not absent[rule]
    return dict(eligible=len(panel.centers), queries=len(queries), rows=len({q.row for q in queries}),
                counts=counts, paired=paired)


def summarize(works):
    works = list(works)
    counts, paired = blank(), Counter()
    for result in works:
        for field in FIELDS:
            counts[field].update(result["counts"][field])
        paired.update(result["paired"])
    totals = {key: sum(r[key] for r in works) for key in ("eligible", "queries", "rows")}
    return dict(**totals, counts=counts, paired=paired)


def check(result):
    counts = result["counts"]
    if ((result["eligible"], result["queries"], result["rows"], result["paired"]["opportunities"])
            != (2607, 1884, 630, 85)
            or tuple(counts[k]["baseline"] for k in FIELDS) != (905, 91, 327, 191, 121)
            or tuple(counts[k]["either_two"] for k in FIELDS) != (421, 1, 9, 7, 0)):
        raise ValueError("Earlier panel counts changed")
    for c in counts.values():
        if c["baseline"] != c["both"] + c["full_failure"] + c["partial_mismatch"] + c["unknown"]:
            raise ValueError("Incomplete accounting of losses")


def run(folder):
    registry = json.loads(INPUTS.read_text(encoding="utf-8"))
    if registry.keys() != EXPECTED.keys():
        raise ValueError("BF-15 panel changed")
    witnesses, panels = [], {}
    for name, meta in {**registry, "XI": dict(sha256=DIGESTS["XI"], exclude_library_ids=[])}.items():
        edition = read_snapshot(folder / (name + ".json"), meta["sha256"])
        witnesses.append(dict(manuscripts=edition["manuscripts"]))
        panels[name] = prepare(edition, exclude=meta["exclude_library_ids"])
        del edition
    check_split(witnesses)
    control = panels.pop("XI")
    if len(control.centers) != 506:
        raise ValueError("XI control changed")
    works = {}
    for name, panel in panels.items():
        result = evaluate(panel, control)
        counts = result["counts"]
        queries, _, alerts, induced, _, foreign = EXPECTED[name]
        if (result["queries"], counts["missing_row"]["baseline"], counts["induced"]["baseline"],
            counts["missing_work"]["baseline"]) != (queries, alerts, induced, foreign):
            raise ValueError(f"BF-15 counts changed for {name}")
        works[name] = result
    pooled = summarize(works.values())
    check(pooled)
    correct, induced = pooled["counts"]["correct"], pooled["counts"]["induced"]
    passed = 10 * induced["both"] <= induced["baseline"] and 2 * correct["both"] >= correct["baseline"]
    return dict(prediction_met=passed, pooled=pooled, works=works)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with the nine BF-15 displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
