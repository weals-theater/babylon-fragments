"""BF-27 on invented queues. Count selections, not permutations."""
import unittest

from batch_transfer import Batch
from two_points import bounds, compare, defer, orders as rank_orders, sensitivity


def hit(key, row, score=5, work="A", confirmed=True):
    return dict(id=key, row=row, score=score, work=work, confirmed=confirmed)


def orders(ranked):
    """Explore adjacent swaps with first occurrences fixed before any move."""
    rows = [(h["work"], h["row"]) for h in ranked]
    firsts = {rows.index(row) for row in rows}
    pending = [tuple(range(len(ranked)))]
    seen = set()
    while pending:
        order = pending.pop()
        if order in seen:
            continue
        seen.add(order)
        yield tuple(ranked[i]["id"] for i in order)
        for k, (a, b) in enumerate(zip(order, order[1:])):
            left, right = ranked[a], ranked[b]
            if (a not in firsts and b in firsts and left["confirmed"] and right["confirmed"]
                    and left["score"] - right["score"] <= 2):
                pending.append(order[:k] + (b, a) + order[k + 2:])


class TwoPointTests(unittest.TestCase):
    def setUp(self):
        self.ranked = [hit("a", 0, 6), hit("b", 0, 6), hit("c", 0),
                       hit("d", 0, work="B"), hit("e", 0, work="B"), hit("f", "x", 4),
                       hit("g", 2, 3), hit("h", "x", 3), hit("i", 3, 2),
                       hit("j", 0, confirmed=False), hit("k", 4, confirmed=False)]

    def test_firsts_pass_repeats_but_cannot_chain_across_three_points_or_suffix(self):
        for allowance, expected in enumerate(("abdcefghijk", "adbfcegihjk", "adfbgceihjk")):
            actual = defer(self.ranked, allowance)
            self.assertEqual("".join(h["id"] for h in actual), expected)
        self.assertEqual(defer(self.ranked), defer(self.ranked, 2))
        with self.assertRaises(ValueError):
            defer(self.ranked, -1)

    def test_bounds_match_distinct_prefix_sets_for_every_cutoff(self):
        legal = list(orders(self.ranked))
        for budget in range(1, len(self.ranked) + 2):
            selections = {frozenset(order[:budget]) for order in legal}
            for wrong in ("", "adg", "bfhi", "abcdefghijk"):
                correct = {h["id"]: (h["work"], h["row"]) for h in self.ranked if h["id"] not in wrong}
                floor = len(correct.keys() & set(legal[0][:budget]))
                safe = [s for s in selections if len(s & correct.keys()) >= floor]
                best = max(len({correct[k] for k in s if k in correct}) for s in safe)
                expected = dict(ceiling=best, selections=len(selections), unsafe=len(selections) - len(safe))
                self.assertEqual(bounds(self.ranked, correct, budget), expected, (budget, wrong))

    def test_wrong_entrant_blocks_later_gain_at_default_budget(self):
        ranked = [hit(f"{i:02d}", i) for i in range(18)]
        ranked += [hit("a", 0), hit("b", 1), hit("c", 18, 3), hit("d", 19, 3)]
        correct = {h["id"]: ("A", h["row"]) for h in ranked}
        self.assertEqual(bounds(ranked, correct), dict(ceiling=20, selections=3, unsafe=0))
        del correct["c"]
        self.assertEqual(bounds(ranked, correct), dict(ceiling=18, selections=3, unsafe=2))
        self.assertEqual(bounds([], {}), dict(ceiling=0, selections=1, unsafe=0))

    def test_two_point_loss_classifies_the_incoming_call_after_ranking(self):
        hits = [hit(f"{i:02x}", i // 2, 4) for i in range(20)] + [hit("14", 10, 2)]
        labels = {h["id"]: ("A", h["row"]) for h in hits[:-1]}
        for masked, expected in ((frozenset(), "present"), (frozenset(["14"]), "withdrawn")):
            batch = Batch(hits, labels, masked)
            report = compare(batch, seed=2)
            self.assertEqual(report["one"]["correct"], 20)
            self.assertEqual(report["two"]["correct"], 19)
            self.assertEqual(report["exchange"], expected + "_4_to_2")
            ties = sensitivity({"A": batch})
            self.assertEqual(ties["pooled"]["two"]["paired_counts"], {"0,-1": 100})
            self.assertEqual(ties["works"]["A"]["vs_one"]["declines"], 100)

    def test_later_exchange_can_restore_precision(self):
        ranked = [hit("a", 0), hit("b", 0), hit("c", 0), hit("d", 1, 3), hit("e", 2, 3)]
        correct = {"a": ("A", 0), "c": ("A", 0), "e": ("A", 2)}
        self.assertEqual(bounds(ranked, correct, 3), dict(ceiling=2, selections=3, unsafe=1))

    def test_duplicate_keys_and_bad_budget(self):
        with self.assertRaises(ValueError):
            rank_orders([hit("a", 0), hit("a", 1)])
        with self.assertRaises(ValueError):
            bounds(self.ranked, {}, -1)
