"""Test whether hiding one sign can break a match.py tie in favour of a wrong row."""
import argparse
from collections import Counter, defaultdict
import json
from pathlib import Path
from typing import NamedTuple, Optional

import match
from pair_support import DIGESTS, check_split
from row_exclusive_pairs import check_baseline
from tablet_readings import features, prepare, read_snapshot
from xi_split import Reading, collect


def masks(tokens):
    """Replace one interior sign at a time, retaining every existing boundary."""
    for i in range(1, len(tokens) - 1):
        if "?" not in tokens[i - 1:i + 2]:
            yield tokens[:i] + ("?",) + tokens[i + 1:]


def row_scores(tokens, pool, minimum=2):
    """Rank individual readings with opaque IDs. Never combine their evidence."""
    lines = {i: [" ".join(text)] for i, (_, text) in enumerate(pool)}
    scores = Counter()
    for hit in match.rank([" ".join(tokens)], lines, minimum=minimum):
        row = pool[hit["id"]][0]
        scores[row] = max(scores[row], hit["score"])
    return scores


def leaders(scores):
    best = max(scores.values(), default=0)
    return {row for row, score in scores.items() if score == best}


def outcome(scores, target):
    top = leaders(scores)
    if not top:
        return "below"
    if len(top) > 1:
        return "tie"
    return "correct" if target in top else "wrong"


class Trial(NamedTuple):
    query: Reading
    pool: list
    target: Optional[int]
    original: Counter


def panel(readings, controls):
    """Fix each reference pool and unmasked result before introducing damage."""
    arms = defaultdict(list)
    for q in readings:
        pool = [(r.row, r.tokens) for r in readings if r.family[0] != q.family[0]]
        if not any(row == q.row for row, _ in pool):
            continue
        absent = [(row, text) for row, text in pool if row != q.row]
        for name, refs, target in (("present", pool, q.row),
                                   ("missing_row", absent, None),
                                   ("missing_work", controls, None)):
            arms[name].append(Trial(q, refs, target, row_scores(q.tokens, refs)))
    return arms


def describe(trial, masked, scores):
    """Inspect subthreshold scores only to explain what happened to the rivals."""
    winner, = leaders(scores)
    before = trial.original
    after = row_scores(masked, trial.pool, minimum=1)
    return dict(reference_rows=len({r for r, _ in trial.pool}),
                query_pairs_before=len(features(trial.query.tokens)),
                query_pairs_after=len(features(masked)),
                tied_score=max(before.values()),
                winner_before=before[winner], winner_after=after[winner],
                other_leaders_after=sorted(after[r] for r in leaders(before) - {winner}),
                runner_up=max((s for r, s in after.items() if r != winner), default=0))


def compare(trials):
    """Count each susceptible reading once, however many masks break its tie."""
    transitions, middle = Counter(), Counter()
    maskable = ties = susceptible = 0
    short = switched = retained_score = 0
    tied_rows, affected = set(), set()
    first = None
    for trial in trials:
        q = trial.query
        variants = list(masks(q.tokens))
        if not variants:
            continue
        maskable += 1
        before = outcome(trial.original, trial.target)
        if before == "tie":
            ties += 1
            tied_rows.add(q.row)
        broken = False
        for i, masked in enumerate(variants):
            short += len(features(masked)) < 2
            scores = row_scores(masked, trial.pool)
            if any(score > trial.original[row] for row, score in scores.items()):
                raise ValueError("A gap cannot add evidence for a row")
            after = outcome(scores, trial.target)
            change = before + "_to_" + after
            transitions[change] += 1
            if i == (len(variants) - 1) // 2:
                middle[change] += 1
            if change == "wrong_to_wrong":
                switched += leaders(trial.original) != leaders(scores)
            if change == "tie_to_wrong":
                broken = True
                retained_score += max(scores.values()) == max(trial.original.values())
                affected.add(q.row)
                if first is None:
                    first = describe(trial, masked, scores)
        susceptible += broken
    return dict(maskable=maskable, maskable_ties=ties, tied_query_rows=len(tied_rows),
                susceptible=susceptible, affected_query_rows=len(affected),
                masks=sum(transitions.values()), masks_below_two_pairs=short,
                transitions=transitions, wrong_row_changed=switched,
                tie_to_wrong_at_original_score=retained_score,
                lower_middle=middle, first_tie_to_wrong=first)


def run(folder):
    xi, ishtar = [read_snapshot(folder / (name + ".json"), DIGESTS[name])
                  for name in ("XI", "ishtar")]
    check_split([xi, ishtar])
    data, audit = collect(xi)
    strict = [r for r in data if not r.spanning]
    refs, control_audit = prepare(ishtar, keep_tokens=True, skip_omitted=True)
    arms = panel(strict, [(row, tokens) for _, row, tokens in refs])
    totals = {}
    for name, trials in arms.items():
        totals[name] = Counter(outcome(t.original, t.target) for t in trials)
        totals[name]["queries"] = len(trials)
    rows = len({t.query.row for t in arms["present"]})
    baseline = dict(query_rows=rows, totals=totals)
    check_baseline(baseline)
    return dict(xi_audit=audit, eligible_before_break_screen=len(data),
                eligible=len(strict), ishtar_audit=control_audit, baseline=baseline,
                comparisons={name: compare(trials) for name, trials in arms.items()})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with XI.json and ishtar.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
