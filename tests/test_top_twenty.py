"""Synthetic review queues. No source records or answer keys."""
import unittest
from unittest.mock import patch

import top_twenty as study
from two_sided_context import Decision, Trial


def item(index, score=3, confirmed=False):
    return study.Suggestion(bytes([index]), score, confirmed)


class ReviewTests(unittest.TestCase):
    def test_promotion_preserves_both_groups_and_all_scores(self):
        a, b = item(1, 2, True), item(2, 4, True)
        c, d, e = item(3, 5), item(4, 5), item(5, 2)
        pool = [e, a, b, d, c]
        self.assertEqual(study.order(pool), [c, d, b, a, e])
        self.assertEqual(study.order(pool, True), [b, a, c, d, e])
        self.assertEqual(pool, [e, a, b, d, c])

    def test_one_slot_per_query(self):
        with self.assertRaisesRegex(ValueError, "Duplicate query"):
            study.order([item(1), item(1, 2, True)])

    def test_tie_block_spanning_cutoff_uses_only_substantive_keys(self):
        prefix = [item(i, 8) for i in range(18)]
        tie = [item(i, 5, i == 20) for i in range(18, 21)]
        result = study.compare(prefix + tie + [item(21, 3)], {tie[-1].key: 0}, set())
        self.assertEqual(result["reviews"], 20)
        self.assertEqual(result["baseline"]["correct"], 0)
        self.assertEqual(result["baseline"]["expected"], "2/3")
        self.assertEqual(result["baseline"]["minimum"], 0)
        self.assertEqual(result["baseline"]["maximum"], 1)
        self.assertEqual(result["priority"]["minimum"], 1)
        self.assertEqual(result["priority"]["expected"], "1")
        self.assertEqual((result["gained"], result["displaced"]), (1, 0))

    def test_more_confirmations_can_displace_a_correct_call(self):
        pool = [item(i) for i in range(20)] + [item(20, 2, True)]
        correct = {x.key: ("work", 0) for x in pool[:20]}
        result = study.compare(pool, correct, set())
        self.assertEqual(result["priority"]["correct"], 19)
        self.assertEqual(result["priority"]["rows"], 1)
        self.assertEqual(result["displaced"], 1)
        self.assertEqual(result["gained"], 0)

    def test_full_and_empty_queues_are_not_padded(self):
        empty = study.compare([], {}, set())
        full = study.compare([item(i) for i in range(20)], {}, set())
        short = study.compare([item(1)], {}, set())
        self.assertIsNone(study.totals([empty])["mean_gain"])
        combined = study.totals([empty, full, short])
        self.assertEqual(combined["active"], 2)
        self.assertEqual(combined["reviews"], 21)
        self.assertEqual(combined["baseline"]["split"], 0)

    def test_mask_does_not_leak_correctness_or_fall_back_after_abstention(self):
        hit, none = Decision(3, {"both": False}), Decision(1, {})
        sample = [Trial(1, 0, hit, hit, hit, True, False),
                  Trial(2, 0, hit, none, none, True, False),
                  Trial(3, 0, none, hit, none, False, False)]
        assignments = [(bytes([i]), i in (1, 2)) for i in range(4)]
        work, present, labels, foreign = study.queues("work", sample, assignments)
        self.assertEqual(len(present), 2)
        self.assertEqual(len(labels), 2)
        self.assertEqual(len(foreign), 1)
        self.assertEqual(work["mixed"]["available"], 1)
        self.assertEqual(work["mixed"]["priority"]["correct"], 0)
        self.assertEqual(work["mixed"]["priority"]["withdrawn"], 1)
        self.assertEqual(work["present"]["priority"]["rows"], 1)
        self.assertEqual(work["missing_row"]["available"], 2)

    def test_registry_reordering_cannot_silently_shift_ties_or_masks(self):
        shuffled = dict.fromkeys(reversed(study.REGISTER_ORDER))
        with patch("top_twenty.bf21.load_panels", return_value=(shuffled, None)):
            with self.assertRaisesRegex(ValueError, "Register order"):
                study.run(None)
