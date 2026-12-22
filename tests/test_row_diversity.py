"""Synthetic BF-23 queues, including false claims on the same reference row."""
import unittest

from row_diversity import combine, defer, evaluate, tie_ranges, variants
from top_twenty import Queue, Suggestion, build_queues
from two_sided_context import Decision, Trial


def item(index, row, confirmed=True, work="work"):
    return Suggestion(bytes([index]), 3, confirmed, (work, row))


def choices(ranked):
    return {rule: (pool, n) for rule, pool, n in variants(ranked)}


class DiversityTests(unittest.TestCase):
    def test_only_confirmed_repeats_move_and_no_calls_disappear(self):
        ranked = [item(0, 7), item(1, 7), item(2, 7), item(3, 8),
                  item(4, 7, False), item(5, 9, False)]
        groups = choices(ranked)
        self.assertEqual(groups["confirmed_firsts"][0],
                         [ranked[i] for i in (0, 3, 1, 2, 4, 5)])
        self.assertEqual(groups["cap_one"][1], 3)
        self.assertEqual(groups["cap_two"][1], 4)
        self.assertEqual(groups["fill_two"][0], [ranked[i] for i in (0, 1, 3, 5, 2, 4)])
        for pool, _ in groups.values():
            self.assertCountEqual(pool, ranked)

    def test_strict_cap_uses_a_matched_prefix_when_the_queue_runs_short(self):
        pool = [item(i, 0) for i in range(5)] + [item(5, 1)]
        labels = {x.key: x.location for x in pool}
        result = evaluate(Queue(pool, labels, set()))
        cap = result["cap_one"]
        self.assertEqual((cap["reviews"], cap["vacancies"]), (2, 4))
        self.assertEqual((cap["baseline_correct"], cap["baseline_rows"]), (2, 1))
        self.assertEqual((cap["gained"], cap["lost"]), (1, 0))
        self.assertEqual(result["fill_one"]["reviews"], 6)
        self.assertEqual(result["fill_one"]["gained"], 0)

    def test_wrong_first_call_can_hide_correct_evidence_for_the_same_row(self):
        pool = [item(0, 0, False), item(1, 0, False)]
        pool.extend(item(i, i, False) for i in range(2, 21))
        labels = {pool[1].key: pool[1].location}
        result = evaluate(Queue(pool, labels, set()))
        self.assertEqual(result["confirmed_firsts"]["correct"], 1)
        self.assertEqual(result["fill_one"]["lost"], 1)
        self.assertEqual(result["fill_one"]["correct"], 0)

    def test_confirmed_errors_can_lower_precision_in_a_new_queue(self):
        pool = [item(i, 0) for i in range(20)] + [item(20, 1)]
        labels = {x.key: x.location for x in pool[:20]}
        result = evaluate(Queue(pool, labels, set()))
        self.assertEqual(result["baseline"]["correct"], 20)
        self.assertEqual(result["confirmed_firsts"]["correct"], 19)
        self.assertEqual(result["confirmed_firsts"]["rows"], 1)

    def test_locations_are_predictions_and_scoped_to_the_reference_work(self):
        def hit(row):
            return Decision(4, {"both": False}, row)

        trial = Trial(0, 70, hit(1), hit(2), hit(3), False, False)
        a = build_queues("A", [trial], [(b"a", True)])
        b = build_queues("B", [trial], [(b"b", False)])
        self.assertEqual(a["present"].items[0].location, ("A", 1))
        self.assertEqual(a["mixed"].items[0].location, ("A", 2))
        self.assertEqual(a["missing_work"].items[0].location, ("XI", 3))
        for arm, n in (("present", 2), ("missing_work", 1)):
            combined = combine([a[arm], b[arm]])
            self.assertEqual(evaluate(combined)["cap_one"]["reviews"], n)

    def test_invalid_caps_and_missing_predictions_fail(self):
        with self.assertRaises(ValueError):
            defer([], 0)
        for location in (None, ("A", None)):
            with self.assertRaises(ValueError):
                defer([Suggestion(b"a", 3, False, location)], 1)

    def test_ties_change_together_for_the_reference_and_challenger(self):
        pool = [item(i, i, False) for i in range(21)]
        ranges = tie_ranges([Queue(pool, {pool[0].key: pool[0].location}, set())])
        for result in ranges.values():
            self.assertEqual(result, dict(rows=[0, 0], correct=[0, 0]))
