"""BF-13. Can deleting the answer make a wrong winner look distinctive?"""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
import json
from pathlib import Path

from pair_support import DIGESTS, check_split
from row_exclusive_pairs import decide
from tablet_readings import features, prepare, read_snapshot
from xi_split import collect


@dataclass(frozen=True)
class Audit:
    frozen: bool
    updated: bool
    productive: int
    choices: int

    @property
    def expected(self):
        return Fraction(self.productive, self.choices) if self.choices else Fraction()


def audit(query, pool, omitted=None):
    """Rank only surviving readings. Check their winning pairs in the full pool."""
    available = [(row, t) for row, t in pool if row != omitted]
    winner = decide(query, available)
    if winner.row is None:
        return winner, None

    visible = features(query)
    shared = set()
    rivals = defaultdict(set)
    others = set()
    for row, tokens in pool:
        overlap = features(tokens) & visible
        if row == winner.row:
            if len(overlap) == winner.score:
                shared.update(overlap)
        else:
            others.add(row)
            for pair in overlap:
                rivals[pair].add(row)

    # One row can be the sole rival for multiple pairs. Deleting it counts once.
    frozen = any(not rivals[pair] for pair in shared)
    productive = set()
    if not frozen:
        for pair in shared:
            if len(rivals[pair]) == 1:
                productive.update(rivals[pair])
    if winner.kept != (frozen or omitted in productive):
        raise ValueError("Pair counts disagree with the single-row deletion check")
    return winner, Audit(frozen, winner.kept, len(productive), len(others))


def empty_counts():
    return Counter(queries=0, below=0, tie=0, alerts=0, frozen=0, updated=0, gained=0)


def tally(counts, winner, evidence):
    counts["queries"] += 1
    if winner.row is None:
        counts["tie" if winner.score else "below"] += 1
        return
    counts["alerts"] += 1
    counts["frozen"] += evidence.frozen
    counts["updated"] += evidence.updated
    counts["gained"] += evidence.updated and not evidence.frozen


def evaluate(readings, controls):
    """Keep XI and control row numbers separate. Return only aggregates."""
    xi, other = empty_counts(), empty_counts()
    groups = defaultdict(empty_counts)
    scores = defaultdict(empty_counts)
    tested, affected = set(), set()
    expected = Fraction()
    productive = choices = 0
    for q in readings:
        origin = q.family[0]
        pool = [(r.row, r.tokens) for r in readings if r.family[0] != origin]
        if not any(row == q.row for row, _ in pool):
            continue
        tested.add(q.row)
        winner, evidence = audit(q.tokens, pool, omitted=q.row)
        tally(xi, winner, evidence)
        tally(groups[origin], winner, evidence)
        if evidence is not None:
            tally(scores["2" if winner.score == 2 else "3+"], winner, evidence)
            expected += evidence.expected
            choices += evidence.choices
            productive += evidence.productive
            if evidence.updated and not evidence.frozen:
                affected.add(q.row)

        # XI is entirely absent here, including its omitted row.
        control, check = audit(q.tokens, controls)
        tally(other, control, check)

    return dict(query_rows=len(tested), affected_rows=len(affected),
                missing_row=xi, missing_work=other, by_provenance=groups,
                alerts_by_score=scores, productive_deletions=productive,
                possible_deletions=choices, expected_gains=str(expected))


def run(folder):
    xi, ishtar = [read_snapshot(folder / (name + ".json"), DIGESTS[name])
                  for name in ("XI", "ishtar")]
    check_split([xi, ishtar])
    data, screen = collect(xi)
    strict = [r for r in data if not r.spanning]
    refs, control_screen = prepare(ishtar, keep_tokens=True, skip_omitted=True)
    result = evaluate(strict, [(row, tokens) for _, row, tokens in refs])
    a, b = result["missing_row"], result["missing_work"]
    if (len(strict), len(refs), result["query_rows"], a["queries"], b["queries"],
        a["alerts"], a["updated"], b["alerts"], b["updated"]) != (
            506, 219, 42, 106, 106, 18, 12, 16, 14):
        raise ValueError("BF-12 panel or alert totals failed to reproduce")
    return dict(xi_screen=screen, eligible_before_break_screen=len(data),
                eligible=len(strict), ishtar_screen=control_screen, **result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with XI.json and ishtar.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2, ensure_ascii=False))
