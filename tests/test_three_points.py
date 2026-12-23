"""BF-28 on invented queues. Exhaust the legal adjacent swaps."""
import unittest

from batch_transfer import Batch
from three_points import bounds, compare, defer, exchanges, orders, sensitivity


def hit(key, row, score=6, work="A", confirmed=True):
    return dict(id=key, row=row, score=score, work=work, confirmed=confirmed)


def legal_orders(ranked):
    """Freeze first occurrences before exploring any moves."""
    rows = [(h["work"], h["row"]) for h in ranked]
    first = {rows.index(row) for row in rows}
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
            if (a not in first and b in first and left["confirmed"] and right["confirmed"]
                    and left["score"] - right["score"] <= 3):
                pending.append(order[:k] + (b, a) + order[k + 2:])


class ThreePointTests(unittest.TestCase):
    def setUp(self):
        self.ranked = [hit("a", 0, 7), hit("b", 0, 7), hit("c", 0),
                       hit("d", 0, work="B"), hit("e", 0, work="B"), hit("f", "x", 5),
                       hit("g", 2, 4), hit("h", "x", 4), hit("i", 3, 3),
                       hit("j", 0, confirmed=False), hit("k", 4, confirmed=False)]

    def test_firsts_cross_three_points_but_cannot_chain_across_four_or_move_suffix(self):
        expected = dict(score="abcdefghijk", tie="abdcefghijk", one="adbfcegihjk",
                        two="adfbgceihjk", three="adfgbicehjk", default="adfgibcehjk")
        queues = orders(self.ranked[::-1])
        for rule, keys in expected.items():
            self.assertEqual("".join(h["id"] for h in queues[rule]), keys, rule)
        self.assertEqual(defer(self.ranked), queues["three"])

    def test_bounds_count_distinct_memberships_at_every_cutoff(self):
        legal = list(legal_orders(self.ranked))
        for budget in range(len(self.ranked) + 2):
            choices = {frozenset(order[:budget]) for order in legal}
            for wrong in ("", "adg", "bfhi", "abcdefghijk"):
                correct = {h["id"]: (h["work"], h["row"]) for h in self.ranked if h["id"] not in wrong}
                floor = len(correct.keys() & set(legal[0][:budget]))
                safe = [s for s in choices if len(s & correct.keys()) >= floor]
                best = max(len({correct[k] for k in s if k in correct}) for s in safe)
                expected = dict(ceiling=best, selections=len(choices), unsafe=len(choices) - len(safe))
                self.assertEqual(bounds(self.ranked, correct, budget), expected, (budget, wrong))

    def test_later_exchange_can_restore_precision_after_wrong_entrant(self):
        ranked = [hit(f"{i:02d}", i) for i in range(18)]
        ranked += [hit("a", 0), hit("b", 1), hit("c", 18, 3), hit("d", 19, 3)]
        correct = {h["id"]: ("A", h["row"]) for h in ranked if h["id"] != "c"}
        self.assertEqual(bounds(ranked, correct), dict(ceiling=18, selections=3, unsafe=2))
        del correct["a"]
        self.assertEqual(bounds(ranked, correct), dict(ceiling=19, selections=3, unsafe=1))
        self.assertEqual(bounds([], {}), dict(ceiling=0, selections=1, unsafe=0))

    def test_duplicate_study_ids_and_invalid_limits(self):
        with self.assertRaises(ValueError):
            orders([hit("a", 0), hit("a", 1, work="B")])
        with self.assertRaises(ValueError):
            bounds(self.ranked, {}, -1)
        with self.assertRaises(ValueError):
            defer(self.ranked, -1)


class ReviewTests(unittest.TestCase):
    def test_correct_displacements_and_net_losses_differ(self):
        # Two correct repeats leave. One new location is right, the other wrong.
        hits = [hit(f"{i:02x}", i // 2, 5) for i in range(20)]
        hits += [hit("14", 10, 2), hit("15", 11, 2)]
        correct = {h["id"]: ("A", h["row"]) for h in hits[:-1]}
        batch = Batch(hits, correct, frozenset(["15"]))
        result = compare(batch)
        self.assertEqual(result["two"]["correct"], 20)
        self.assertEqual(result["three"]["correct"], 19)
        self.assertEqual(result["vs_two"], dict(swaps=2, displaced=2, replacements=1,
                                                gained=1, lost=0))
        self.assertEqual(result["errors"], {"withdrawn_2": 1})
        self.assertEqual(result["counts"]["ceiling"], 11)
        ties = sensitivity({"A": batch})
        self.assertEqual(ties["pooled"]["vs_two"]["paired_counts"], {"1,-1": 100})
        self.assertEqual(ties["works"]["A"]["vs_two"]["swaps"], [2, 2])
        self.assertEqual(ties["incoming_errors"], {"A": {"withdrawn_2": 100}})

    def test_two_wrong_entrants_are_counted_separately(self):
        hits = [hit(f"{i:02x}", i // 2, 6) for i in range(20)]
        hits += [hit("14", 10, 3), hit("15", 11, 3)]
        correct = {h["id"]: ("A", h["row"]) for h in hits[:20]}
        report = compare(Batch(hits, correct, frozenset(["14"])), seed=0)
        self.assertEqual(report["errors"], {"withdrawn_3": 1, "present_3": 1})
        self.assertEqual(report["vs_score"]["replacements"], 0)
        self.assertEqual(report["three"]["correct"], 18)

    def test_a_swap_can_leave_correct_calls_and_coverage_unchanged(self):
        a, b, c = hit("a", 1), hit("b", 1), hit("c", 2, 3)
        self.assertEqual(exchanges([a, b], [a, c], {"a": ("A", 1)}),
                         dict(swaps=1, displaced=0, replacements=0, gained=0, lost=0))
