"""BF-33 on invented suggestions, including changes inside a fixed review list."""
from itertools import permutations
import unittest

from batch_transfer import Batch
from eight_points import BF33, check_seven, same_membership
from six_points import bounds, compare, orders, prefix_changes, sensitivity


def hit(i, row, score, work="A", confirmed=True):
    return dict(id=f"{i:02x}", work=work, row=row, score=score, confirmed=confirmed)


def short_list(work, gap, wrong=None):
    hits = [hit(0, 0, 12, work), hit(1, 0, gap + 2, work), hit(2, 1, 2, work)]
    return Batch(hits, {h["id"]: (work, h["row"]) for i, h in enumerate(hits) if i != wrong})


class EightPointTests(unittest.TestCase):
    def test_empty_and_singleton_lists_have_no_shorter_nonempty_prefix(self):
        empty = dict(moved=0, prefixes=0, row_wins=0, row_losses=0, call_wins=0, call_losses=0)
        self.assertEqual(prefix_changes([], [], {}), empty)
        first, other = hit(0, 0, 3), hit(1, 1, 2)
        self.assertEqual(prefix_changes([first], [other], {"00": ("A", 0)}), dict(empty, moved=1))

    def test_unequal_budgets_cannot_be_compared(self):
        with self.assertRaises(ValueError):
            prefix_changes([hit(0, 0, 3)], [], {})

    def test_every_order_against_direct_counts_at_each_shorter_cutoff(self):
        hits = [hit(0, 0, 12), hit(1, 0, 10), hit(2, 0, 3, "B"), hit(3, 1, 2), hit(4, 2, 2)]
        correct = {h["id"]: (h["work"], h["row"]) for h in hits if h["id"] != "03"}

        def counts(queue, k):
            labels = [correct[h["id"]] for h in queue[:k] if h["id"] in correct]
            return len(set(labels)), len(labels)

        for order in permutations(hits):
            expected = dict(moved=sum(a != b for a, b in zip(hits, order)), prefixes=4)
            for i, metric in enumerate(("row", "call")):
                changes = [counts(order, k)[i] - counts(hits, k)[i] for k in range(1, 5)]
                expected[metric + "_wins"] = sum(d > 0 for d in changes)
                expected[metric + "_losses"] = sum(d < 0 for d in changes)
            self.assertEqual(prefix_changes(hits, list(order), correct), expected)

    def test_eight_crosses_the_weaker_repeat_only_and_preserves_the_suffix(self):
        hits = [hit(0, 0, 12), hit(1, 0, 11), hit(2, 0, 10), hit(3, 1, 2),
                hit(4, 2, 2), hit(5, 3, 14, confirmed=False)]
        queues = orders(hits[::-1], study=BF33)
        self.assertEqual(queues["seven"], hits)
        self.assertEqual(queues["eight"], [hits[i] for i in (0, 1, 3, 4, 2, 5)])
        self.assertEqual(queues["default"], [hits[i] for i in (0, 3, 4, 1, 2, 5)])

    def test_a_loss_at_slot_twenty_does_not_count_as_a_shorter_prefix_loss(self):
        hits = [hit(i, i, 12) for i in range(19)] + [hit(19, 0, 10), hit(20, 19, 2)]
        correct = {h["id"]: ("A", h["row"]) for h in hits[:20]}
        report = compare(Batch(hits, correct, frozenset([hits[-1]["id"]])), study=BF33)
        change = report["vs_seven"]
        self.assertEqual((change["swaps"], change["moved"], change["net_loss"]), (1, 1, 1))
        self.assertEqual((change["prefixes"], change["call_losses"]), (19, 0))
        self.assertEqual(report["errors"], {"withdrawn_2": 1})
        self.assertEqual(bounds(hits, correct, study=BF33), dict(ceiling=19, selections=2, unsafe=1))

    def test_same_membership_can_cost_one_correct_match_at_a_shorter_cutoff(self):
        report = compare(short_list("A", 8, wrong=2), study=BF33)
        self.assertEqual(report["seven"], report["eight"])
        change = report["vs_seven"]
        self.assertEqual((change["swaps"], change["moved"], change["prefixes"]), (0, 2, 2))
        self.assertEqual((change["row_losses"], change["call_losses"]), (0, 1))

    def test_paired_trials_keep_work_level_prefix_wins_and_losses_separate(self):
        batches = {"A": short_list("A", 8, wrong=2), "B": short_list("B", 8, wrong=1),
                   "C": short_list("C", 9)}
        report = sensitivity(batches, study=BF33)
        for key in ("eight", "vs_seven"):
            stats = report["pooled"][key]
            self.assertEqual((stats["identical"], stats["ordered_same"]), (100, 0))
            self.assertEqual(stats["moved"], [4, 4])
            self.assertEqual(stats["prefixes"], [6, 6])
            for metric in ("row_wins", "call_wins", "call_losses"):
                self.assertEqual(stats[metric], [1, 1])
        self.assertEqual(report["works"]["C"]["vs_seven"]["ordered_same"], 100)
        self.assertEqual(report["works"]["C"]["vs_default"]["row_losses"], [1, 1])

    def test_prediction_checks_both_baselines_and_every_order(self):
        fixed = compare(short_list("A", 8), study=BF33)
        trials = sensitivity({"A": short_list("A", 8)}, study=BF33)
        report = dict(fixed={"present": fixed}, ties={"present": trials})
        self.assertTrue(same_membership(report))
        for name in ("vs_seven", "vs_default"):
            with self.subTest(comparison=name):
                mismatch = dict(fixed, **{name: dict(fixed[name], swaps=1)})
                changed = dict(report, fixed={"present": fixed, "missing_work": mismatch})
                self.assertFalse(same_membership(changed))
                pooled = trials["pooled"]
                changed = dict(pooled, **{name: dict(pooled[name], identical=99)})
                self.assertFalse(same_membership(dict(report, ties={"mixed": {"pooled": changed}})))

    def test_prior_counts_tie_losses_and_negative_controls_are_checked(self):
        present = compare(short_list("A", 8), study=BF33)
        control = compare(Batch([], {}), study=BF33)
        fixed = dict(present=present, missing_row=control, missing_work=control)
        report = dict(fixed=fixed, ties={"present": {"pooled": {"seven": {"declines": 0}}}})
        check_seven(report, {"present": (2, 3, 0)})
        with self.assertRaisesRegex(ValueError, "BF-32"):
            check_seven(report, {"present": (2, 3, 1)})
        fixed["missing_row"] = present
        with self.assertRaisesRegex(ValueError, "missing_row"):
            check_seven(report, {"present": (2, 3, 0)})
