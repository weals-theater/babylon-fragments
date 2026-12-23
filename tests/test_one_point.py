"""Invented BF-26 queues. Enumerate legal adjacent swaps independently."""
import unittest

from batch_transfer import Batch
from one_point import ceiling, compare, defer, orders


def hit(key, row, score=4, work="A", confirmed=True):
    return dict(id=key, row=row, score=score, work=work, confirmed=confirmed)


def legal_orders(ranked):
    locations = [(h["work"], h["row"]) for h in ranked]
    first = {locations.index(row) for row in locations}
    pending = [tuple(range(len(ranked)))]
    seen = set()
    while pending:
        order = pending.pop()
        if order in seen:
            continue
        seen.add(order)
        yield [ranked[i]["id"] for i in order]
        for k, (a, b) in enumerate(zip(order, order[1:])):
            left, right = ranked[a], ranked[b]
            if (a not in first and b in first and left["confirmed"] and right["confirmed"]
                    and left["score"] - right["score"] <= 1):
                pending.append(order[:k] + (b, a) + order[k + 2:])


class OnePointTests(unittest.TestCase):
    ranked = [hit("a", 0, 5), hit("b", 0, 5), hit("c", 0, 5),
              hit("d", 0, work="B"), hit("e", 0, work="B"), hit("f", "x"),
              hit("g", 1, 3), hit("h", "x", 3), hit("i", 2, 2),
              hit("j", 0, confirmed=False), hit("k", 3, confirmed=False)]

    def test_stable_firsts_cannot_chain_across_two_points_or_into_suffix(self):
        self.assertEqual([h["id"] for h in defer(self.ranked)], list("adfbcgeihjk"))
        self.assertEqual([h["id"] for h in defer(self.ranked, 0)], list("abcdfeghijk"))
        with self.assertRaises(ValueError):
            defer(self.ranked, -1)

    def test_ceiling_matches_legal_swaps_at_every_budget(self):
        legal = list(legal_orders(self.ranked))
        for wrong in ("", "ade", "dg", "bchi", "abcdefghijk"):
            correct = {h["id"]: (h["work"], h["row"]) for h in self.ranked if h["id"] not in wrong}
            for budget in range(1, len(self.ranked) + 2):
                calls = [[correct[k] for k in order[:budget] if k in correct]
                         for order in legal]
                best = max(len(set(rows)) for rows in calls if len(rows) >= len(calls[0]))
                self.assertEqual(ceiling(self.ranked, correct, budget), best, (wrong, budget))

    def test_wrong_entrant_blocks_later_gain_without_losing_correct_calls(self):
        ranked = [hit(f"{i:02d}", i) for i in range(18)]
        ranked += [hit("a", 0), hit("b", 1), hit("c", 18, 3), hit("d", 19, 3)]
        correct = {h["id"]: ("A", h["row"]) for h in ranked}
        self.assertEqual(ceiling(ranked, correct), 20)
        del correct["c"]
        self.assertEqual(ceiling(ranked, correct), 18)
        self.assertEqual(ceiling([], {}), 0)

    def test_allowing_one_point_can_displace_a_correct_call(self):
        ranked = [hit(f"{i:02d}", i // 2) for i in range(20)] + [hit("20", 10, 3)]
        correct = {h["id"]: ("A", h["row"]) for h in ranked[:20]}
        result = compare(Batch(ranked, correct))
        self.assertEqual(result["tie"]["correct"], 20)
        self.assertEqual(result["one"]["correct"], 19)
        self.assertEqual(result["one"]["rows"], 10)
        self.assertEqual(result["one"]["retained"], 0)
        self.assertEqual(result["counts"]["ceiling"], 10)

    def test_later_swap_can_restore_precision_after_a_loss(self):
        ranked = [hit("a", 0), hit("b", 0), hit("c", 0), hit("d", 1, 3), hit("e", 2, 3)]
        correct = {"a": ("A", 0), "c": ("A", 0), "e": ("A", 2)}
        # d replaces c first. Only after e replaces the wrong b can we count the gain.
        self.assertEqual(ceiling(ranked, correct, 3), 2)

    def test_ordering_preserves_evidence_and_rejects_duplicate_study_ids(self):
        before = [dict(h) for h in self.ranked]
        result = orders(self.ranked)
        self.assertEqual(self.ranked, before)
        for queue in result.values():
            self.assertCountEqual(queue, before)
            self.assertEqual(queue[-2:], before[-2:])
        with self.assertRaises(ValueError):
            orders([hit("a", 0), hit("a", 1)])
