"""BF-35 on invented lists with one new location behind a block of repeats."""
from itertools import combinations_with_replacement
import unittest

from batch_transfer import Batch
from six_points import compare, orders, sensitivity
from ten_points import BF35, check_nine, predictions


def block(scores=(12, 12, 12), *, distinct=8, wrong=()):
    entries = [(i, 15) for i in range(distinct)] + list(enumerate(scores)) + [(distinct, 2)]
    hits = [dict(id=f"{i:02x}", work="A", row=row, score=score, confirmed=True)
            for i, (row, score) in enumerate(entries)]
    correct = {h["id"]: ("A", h["row"]) for i, h in enumerate(hits) if i not in wrong}
    return Batch(hits, correct)


class TenPointTests(unittest.TestCase):
    def test_one_promotion_can_close_several_gaps_with_no_new_full_list_line(self):
        def selected(queue, k):
            return {h["id"] for h in queue[:k]}

        for start, stops in ((8, [9, 10, 11]), (15, [16, 17])):
            batch = block((12,) * len(stops), distinct=start)
            ranked = orders(batch.hits, study=BF35)
            self.assertEqual(ranked["ten"], ranked["default"])
            changed = [k for k in range(1, len(batch.hits))
                       if selected(ranked["nine"], k) != selected(ranked["ten"], k)]
            self.assertEqual(changed, stops)
            change = compare(batch, study=BF35)["vs_nine"]
            self.assertEqual((change["row_wins"], change["call_losses"]), (len(stops), 0))
            self.assertEqual((change["gained"], change["swaps"]), (0, 0))

    def test_only_ten_point_crossings_close_new_gaps(self):
        # Nine already passes scores of 11. Only Default passes scores of 13.
        for scores in combinations_with_replacement((13, 12, 11), 5):
            result = compare(block(scores), study=BF35)
            self.assertEqual(result["vs_nine"]["row_wins"], scores.count(12), scores)
            self.assertEqual(result["vs_default"]["row_losses"], scores.count(13), scores)
            self.assertEqual(result["vs_default"]["moved"] == 0, 13 not in scores)

    def test_a_wrong_first_delays_the_only_correct_call_for_one_location(self):
        # The repeat at position nine supplies the first correct match for row zero.
        result = compare(block(wrong=(0, 11)), study=BF35)
        change = result["vs_nine"]
        self.assertEqual((change["row_losses"], change["call_losses"]), (1, 3))
        self.assertEqual((change["lost"], change["net_loss"]), (0, 0))

    def test_equal_prefix_counts_can_hide_an_eleven_point_order_difference(self):
        trial = sensitivity({"A": block((13,), wrong=(8, 9))}, study=BF35)
        change = trial["pooled"]["vs_default"]
        self.assertEqual((change["identical"], change["ordered_same"]), (100, 0))
        self.assertEqual(change["moved"], [2, 2])
        for metric in ("row_wins", "row_losses", "call_wins", "call_losses"):
            self.assertEqual(change[metric], [0, 0])

    def test_the_tied_repeat_at_twenty_determines_whether_a_substitution_costs_a_line(self):
        # Only one of the tied repeats is correct. Ten always selects the
        # withdrawn query ahead of both, even when Nine selects the wrong repeat.
        batch = block((12, 12), distinct=19, wrong=(0, 20, 21))
        batch = batch._replace(withdrawn=frozenset([batch.hits[-1]["id"]]))
        change = compare(batch, study=BF35)["vs_nine"]
        self.assertEqual((change["lost"], change["net_loss"]), (1, 1))
        trial = sensitivity({"A": batch}, study=BF35)
        paired = trial["pooled"]["vs_nine"]
        self.assertEqual(paired["swaps"], [1, 1])
        losses = paired["declines"]
        self.assertTrue(0 < losses < 100)
        self.assertEqual(paired["paired_counts"], {"-1,-1": losses, "0,0": 100 - losses})
        self.assertEqual(trial["incoming_errors"]["A"], {"withdrawn_2": losses})
        self.assertEqual(trial["pooled"]["vs_default"]["ordered_same"], 100)

    def test_an_earlier_gain_can_leave_a_gap_to_unrestricted_search(self):
        def panel(batch):
            return dict(fixed={"present": compare(batch, study=BF35)},
                        ties={"present": sensitivity({"A": batch}, study=BF35)})

        unchanged = panel(Batch([], {}))
        partial = panel(block((13, 12)))
        self.assertEqual(predictions(partial, unchanged, unchanged),
                         dict(membership_prediction=True, early_gain_prediction=True,
                              shorter_lists_behind_default=1, matches_default_order=False))
        closed = panel(block())
        result = predictions(closed, unchanged, unchanged)
        self.assertTrue(result["matches_default_order"])
        self.assertEqual(result["shorter_lists_behind_default"], 0)
        self.assertFalse(predictions(unchanged, closed, closed)["early_gain_prediction"])

    def test_membership_includes_other_panels_and_alternate_tie_orders(self):
        fixed = compare(block(), study=BF35)
        ties = sensitivity({"A": block()}, study=BF35)
        primary = dict(fixed={"present": fixed}, ties={"present": ties})
        changed = compare(block((12,), distinct=19, wrong=(20,)), study=BF35)
        control = dict(fixed={"missing_work": changed}, ties={"present": ties})
        self.assertFalse(predictions(primary, primary, control)["membership_prediction"])
        ties["pooled"]["vs_nine"]["swaps"] = [0, 1]
        self.assertFalse(predictions(primary, primary, primary)["membership_prediction"])

    def test_prior_results_and_absence_controls_are_checked(self):
        empty = compare(Batch([], {}), study=BF35)
        fixed = dict(present=empty, missing_row=empty, missing_work=empty)
        report = dict(fixed=fixed, ties={"present": {"pooled": {"nine": {"declines": 0}}}})
        check_nine(report, {"present": (0, 0, 0)})
        with self.assertRaisesRegex(ValueError, "BF-34"):
            check_nine(report, {"present": (0, 0, 1)})
        fixed["missing_row"] = compare(block(), study=BF35)
        with self.assertRaisesRegex(ValueError, "missing_row"):
            check_nine(report, {"present": (0, 0, 0)})
