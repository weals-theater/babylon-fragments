"""Explain the BF-17 overlap warning using only searchable passages."""
from collections import defaultdict
from dataclasses import dataclass


def positions(lines):
    starts = defaultdict(list)
    for line, text in enumerate(lines):
        tokens = text.split()
        for offset, pair in enumerate(zip(tokens, tokens[1:])):
            if "?" not in pair:
                starts[pair].append((line, offset))
    return starts


def apart(a, b):
    return any(i != j or abs(x - y) >= 2 for i, x in a for j, y in b)


def separate(left, right, exclusive):
    """The same pair types must have disjoint occurrences in both passages."""
    for a in exclusive:
        for b in (left.keys() & right.keys()) - {a}:
            if apart(left[a], left[b]) and apart(right[a], right[b]):
                return True
    return False


@dataclass(frozen=True)
class Support:
    key: object
    pair_count: int
    exclusive: frozenset
    separate: bool


@dataclass(frozen=True)
class Profile:
    score: int
    runner: int
    query_pairs: int
    supports: tuple

    @property
    def low_coverage(self):
        return (self.query_pairs > 2 * self.score and
                all(s.pair_count > 2 * self.score for s in self.supports))

    @property
    def overlapping(self):
        return not any(s.separate for s in self.supports)

    @property
    def flagged(self):
        return bool(self.supports) and self.score == 2 and self.low_coverage and self.overlapping

    def annotation(self):
        return {
            "flag": "weak_pair_overlap",
            "reason": "Review this row. Only two pairs match. They cover less than half "
                      "of the distinct pairs in the query and in each top reading with an exclusive pair. "
                      "No such reading supports separate positions in both texts.",
            "query_pairs": self.query_pairs,
            "min_qualifying_candidate_pairs": min(s.pair_count for s in self.supports),
        }


def profile(query, candidates, hits, candidate_rows=None):
    """Use all score-one and higher hits, before applying the display cutoff."""
    if not hits or hits[0]["score"] < 2:
        return None

    def row(key):
        return key if candidate_rows is None else candidate_rows[key]

    score = hits[0]["score"]
    winner = row(hits[0]["id"])
    rivals = set()
    runner = 0
    top = []
    for hit in hits:
        if row(hit["id"]) != winner:
            if hit["score"] == score:
                return None
            runner = max(runner, hit["score"])
            rivals.update(tuple(e["pair"]) for e in hit["evidence"])
        elif hit["score"] == score:
            top.append(hit["id"])

    left = positions(query)
    supports = []
    for key in top:
        right = positions(candidates[key])
        unique = frozenset((left.keys() & right.keys()) - rivals)
        if unique:
            supports.append(Support(key, len(right), unique, separate(left, right, unique)))
    return Profile(score, runner, len(left), tuple(supports))
