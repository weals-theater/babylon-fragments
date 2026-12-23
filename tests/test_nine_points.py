"""BF-34 on invented lists with competing repeats at the review boundary."""
from itertools import product
import unittest

from batch_transfer import Batch
from nine_points import BF34, check_eight, predictions
from six_points import compare, orders, sensitivity


def hit(i, row, score, confirmed=True):
    return dict(id=f"{i:02x}", work="A", row=row, score=score, confirmed=confirmed)


def boundary(*, extra_first=False, wrong=()):
    """Two repeats precede two or three new locations with equal scores."""
    hits = [hit(i, i, 15) for i in range(16)]
    hits += [hit(16, 0, 12), hit(17, 1, 11), hit(18, 16, 2), hit(19, 17, 2)]
    hits.append(hit(20, 18, 2, confirmed=extra_first))
    correct = {h["id"]: ("A", h["row"]) for i, h in enumerate(hits) if i not in wrong}
    return Batch(hits, correct)


class NinePointTests(unittest.TestCase):
    def test_same_twenty_but_nine_passes_only_one_of_the_two_repeats(self):
        batch = boundary()
        ranked = orders(batch.hits, study=BF34)
        for rule, indices in (("eight", (16, 17, 18, 19)), ("nine", (16, 18, 19, 17)),
                              ("default", (18, 19, 16, 17))):
            self.assertEqual(ranked[rule][16:20], [batch.hits[i] for i in indices])
        trials = sensitivity({"A": batch}, study=BF34)["pooled"]
        for key, field in (("vs_eight", "row_wins"), ("vs_default", "row_losses")):
            change = trials[key]
            self.assertEqual((change["identical"], change["ordered_same"]), (100, 0))
            self.assertEqual(change["moved"], [3, 3])
            self.assertEqual(change[field], [2, 2])

    def test_a_line_gain_at_nineteen_can_hide_a_call_loss_at_eighteen(self):
        result = compare(boundary(wrong=(18,)), study=BF34)
        change = result["vs_eight"]
        self.assertEqual((change["swaps"], change["net_loss"]), (0, 0))
        self.assertEqual((change["row_wins"], change["call_losses"]), (1, 1))

    def test_a_third_first_can_displace_a_correct_repeat_at_twenty(self):
        result = compare(boundary(extra_first=True, wrong=(20,)), study=BF34)
        change = result["vs_eight"]
        self.assertEqual((change["displaced"], change["replacements"], change["net_loss"]),
                         (1, 0, 1))
        self.assertEqual(result["errors"], {"present_2": 1})
        self.assertEqual(result["correct_exit_scores"], {11: 1})
        self.assertEqual(result["counts"]["unsafe"], 1)
        self.assertEqual(result["vs_default"]["swaps"], 0)

    def test_swapping_two_errors_changes_membership_with_equal_totals(self):
        result = compare(boundary(extra_first=True, wrong=(17, 20)), study=BF34)
        self.assertEqual(result["eight"], result["nine"])
        self.assertEqual(result["vs_eight"]["swaps"], 1)

    def test_every_prefix_retains_members_common_to_eight_and_default(self):
        # Each first can only move up and each repeat can only move down.
        # Where both endpoints select the same IDs, Nine must select them too.
        scores = (13, 12, 11, 3, 2)
        for rows in product(range(3), repeat=len(scores)):
            hits = [hit(i, row, scores[i]) for i, row in enumerate(rows)]
            ranked = orders(hits, study=BF34)
            for k in range(len(hits) + 1):
                eight, nine, default = [{h["id"] for h in ranked[rule][:k]}
                                        for rule in ("eight", "nine", "default")]
                self.assertTrue((eight & default) <= nine <= (eight | default), (rows, k))

    def test_same_membership_and_earlier_gain_do_not_require_default_order(self):
        def report(batch):
            return dict(fixed={"present": compare(batch, study=BF34)},
                        ties={"present": sensitivity({"A": batch}, study=BF34)})

        unchanged = report(Batch([], {}))
        good = report(boundary())
        result = predictions(good, unchanged, unchanged)
        self.assertEqual(result, dict(membership_prediction=True, early_gain_prediction=True,
                                      matches_default_order=False))
        early_loss = report(boundary(wrong=(18,)))
        self.assertFalse(predictions(early_loss, good, good)["early_gain_prediction"])
        self.assertTrue(predictions(unchanged, unchanged, unchanged)["matches_default_order"])

    def test_an_alternate_or_control_substitution_refutes_membership(self):
        fixed = compare(boundary(), study=BF34)
        ties = sensitivity({"A": boundary()}, study=BF34)
        panel = dict(fixed={"present": fixed}, ties={"present": ties})
        changed = compare(boundary(extra_first=True, wrong=(17, 20)), study=BF34)
        control = dict(fixed={"missing_work": changed}, ties={"present": ties})
        self.assertFalse(predictions(panel, panel, control)["membership_prediction"])
        # One order can disagree even when the minimum number of swaps is zero.
        ties["pooled"]["vs_default"]["swaps"] = [0, 1]
        self.assertFalse(predictions(panel, panel, panel)["membership_prediction"])

    def test_eight_point_checkpoint_and_absence_controls_reject_drift(self):
        empty = compare(Batch([], {}), study=BF34)
        fixed = dict(present=empty, missing_row=empty, missing_work=empty)
        report = dict(fixed=fixed, ties={"present": {"pooled": {"eight": {"declines": 0}}}})
        check_eight(report, {"present": (0, 0, 0)})
        with self.assertRaisesRegex(ValueError, "BF-33"):
            check_eight(report, {"present": (0, 0, 1)})
        fixed["missing_work"] = compare(boundary(), study=BF34)
        with self.assertRaisesRegex(ValueError, "missing_work"):
            check_eight(report, {"present": (0, 0, 0)})
