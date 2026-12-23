"""BF-32 on synthetic queues with known substitutions at the cutoff."""
import unittest

from batch_transfer import Batch
from seven_points import BF32, check_six, predictions
from six_points import BF31, bounds, compare, orders, sensitivity


def hit(index, row, score, work="A", confirmed=True):
    return dict(id=f"{index:02x}", work=work, row=row, score=score, confirmed=confirmed)


def last_slot(work, gap, *, wrong=()):
    """Nineteen certain firsts, a repeat and one competing first."""
    hits = [hit(i, i, 12, work) for i in range(19)]
    hits += [hit(19, 0, gap + 2, work), hit(20, 19, 2, work)]
    correct = {h["id"]: (work, h["row"]) for i, h in enumerate(hits) if i not in wrong}
    return Batch(hits, correct)


class SevenPointTests(unittest.TestCase):
    def test_seven_is_inclusive_but_a_chain_cannot_cross_eight(self):
        # A first for work B passes both repeats. The tied firsts scoring
        # two can pass only the weaker repeat, in their original ID order.
        hits = [hit(0, 0, 11), hit(1, 0, 10), hit(2, 0, 9), hit(3, 0, 3, "B"),
                hit(4, 1, 2), hit(5, 2, 2), hit(6, 3, 15, confirmed=False)]
        queues = orders(hits[::-1], study=BF32)
        self.assertEqual(queues["seven"], [hits[i] for i in (0, 3, 1, 4, 5, 2, 6)])
        self.assertEqual(queues["six"], [hits[i] for i in (0, 1, 3, 2, 4, 5, 6)])
        earlier = orders(hits)
        self.assertEqual(earlier, orders(hits, study=BF31))
        self.assertEqual(earlier, {k: v for k, v in queues.items() if k != "seven"})

    def test_ceiling_and_legal_sets_change_at_the_boundary(self):
        for gap, six, seven in [(6, 2, 2), (7, 1, 2), (8, 1, 1)]:
            batch = last_slot("A", gap)
            for study, count in [(BF31, six), (BF32, seven)]:
                with self.subTest(gap=gap, study=study):
                    result = bounds(batch.hits, batch.correct, study=study)
                    ceiling = 20 if count == 2 else 19
                    self.assertEqual(result, dict(ceiling=ceiling, selections=count, unsafe=0))

    def test_a_repeat_can_be_the_only_correct_call_for_its_row(self):
        # The first prediction for row zero was wrong. Replacing its repeat
        # leaves both totals unchanged but loses the only correct match there.
        result = compare(last_slot("A", 7, wrong=(0,)), study=BF32)
        self.assertEqual(result["six"]["rows"], result["seven"]["rows"])
        self.assertEqual(result["vs_six"], dict(swaps=1, displaced=1, replacements=1,
                                                 net_loss=0, gained=1, lost=1))

    def test_two_correct_exits_can_cost_one_match_and_gain_one_line(self):
        hits = [hit(i, i, 12) for i in range(18)]
        hits += [hit(18, 0, 9), hit(19, 1, 9), hit(20, 18, 2), hit(21, 19, 2)]
        correct = {h["id"]: ("A", h["row"]) for h in hits[:-1]}
        result = compare(Batch(hits, correct, frozenset([hits[-1]["id"]])), study=BF32)
        self.assertEqual(result["vs_six"], dict(swaps=2, displaced=2, replacements=1,
                                                 net_loss=1, gained=1, lost=0))
        self.assertEqual(result["seven"]["retained"], 1)
        self.assertEqual(result["errors"], {"withdrawn_2": 1})
        self.assertEqual(result["correct_exit_scores"], {9: 2})
        self.assertEqual(result["counts"]["ceiling"], 19)
        self.assertEqual(result["counts"]["unsafe"], 1)

    def test_opposite_changes_by_work_cancel_and_an_earlier_loss_persists(self):
        batches = {"A": last_slot("A", 7, wrong=(20,)),
                   "B": last_slot("B", 7, wrong=(19,)),
                   "C": last_slot("C", 6, wrong=(20,))}
        report = sensitivity(batches, study=BF32)
        self.assertEqual(report["works"]["A"]["joint"], {"0,-1": 100})
        self.assertEqual(report["works"]["B"]["joint"], {"0,1": 100})
        self.assertEqual(report["works"]["C"]["joint"], {"-1,-1": 100})
        self.assertEqual(report["pooled"]["joint"], {"-1,-1": 100})
        self.assertEqual(report["pooled"]["vs_six"]["paired_counts"], {"1,0": 100})
        self.assertEqual(report["incoming_errors"], {"A": {"present_2": 100}})

    def test_equal_counts_can_hide_different_ids_at_eight_points(self):
        batch = last_slot("A", 8, wrong=(19, 20))
        result = compare(batch, study=BF32)
        self.assertEqual(result["seven"], result["default"])
        self.assertEqual(result["vs_default"]["swaps"], 1)
        ranges = sensitivity({"A": batch}, study=BF32)["pooled"]
        self.assertEqual(ranges["vs_default"]["identical"], 0)
        self.assertEqual(ranges["vs_six"]["identical"], 100)

    def test_predictions_require_retained_lines_and_check_both_mixed_orders(self):
        gain = compare(last_slot("A", 7), study=BF32)
        unchanged = compare(last_slot("A", 8), study=BF32)
        loss = compare(last_slot("A", 7, wrong=(20,)), study=BF32)

        def evaluate(present, mixed, declines):
            ties = {"mixed": {"pooled": {"vs_six": {"declines": declines}}}}
            return predictions(dict(fixed=dict(present=present, mixed=mixed), ties=ties))

        self.assertEqual(evaluate(gain, unchanged, 0),
                         dict(present_prediction=True, mixed_prediction=True))
        self.assertFalse(evaluate(unchanged, unchanged, 0)["present_prediction"])
        self.assertFalse(evaluate(gain, loss, 0)["mixed_prediction"])
        self.assertFalse(evaluate(gain, unchanged, 1)["mixed_prediction"])
        # An extra line on balance could still hide a lost original line.
        changed = dict(gain, vs_six=dict(gain["vs_six"], lost=1, gained=2))
        self.assertFalse(evaluate(changed, unchanged, 0)["present_prediction"])

    def test_checkpoint_rejects_baseline_drift_and_correct_calls_in_controls(self):
        clean = compare(Batch([], {}), study=BF32)
        fixed = dict(present=clean, missing_row=clean, missing_work=clean)
        report = dict(fixed=fixed, ties={"present": {"pooled": {"six": {"declines": 0}}}})
        check_six(report, {"present": (0, 0, 0)})
        with self.assertRaisesRegex(ValueError, "BF-31"):
            check_six(report, {"present": (0, 0, 1)})
        fixed["missing_work"] = compare(last_slot("A", 7), study=BF32)
        with self.assertRaisesRegex(ValueError, "missing_work"):
            check_six(report, {"present": (0, 0, 0)})
