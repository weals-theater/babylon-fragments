"""Invented inputs for the narrow veto and its safeguards."""
import unittest

from false_alert_cost import blank
from weak_pair_veto import RULES, assess, decide


def kept(query, *records):
    hit = decide(query.split(), [(row, s.split()) for row, s in records])
    return set(RULES) & hit.passed


LONG = "A B C D E F"
WEAK = (1, "A B C X Y Z")
RIVAL = (2, "D E X")


class WeakPairTests(unittest.TestCase):
    def test_exact_half_on_either_side_survives(self):
        self.assertEqual(kept("A B C D E", WEAK), set(RULES))
        self.assertEqual(kept(LONG, (1, "A B C X Y")), set(RULES))

    def test_no_rival_protects_against_a_close_race_veto(self):
        self.assertEqual(kept(LONG, WEAK), {"exclusive", "close", "both"})
        self.assertEqual(kept(LONG, WEAK, RIVAL), {"exclusive"})

    def test_separate_occurrences_protect_despite_a_one_pair_rival(self):
        refs = [(1, "A B X ? Y E F Z"), RIVAL]
        self.assertEqual(kept(LONG, *refs), {"exclusive", "overlap", "both"})

    def test_different_warnings_need_not_coincide(self):
        self.assertEqual(kept(LONG, (1, "A B X ? Y E F Z")),
                         {"exclusive", "close", "overlap", "both"})

    def test_only_a_top_reading_with_exclusive_support_can_protect(self):
        short = (1, "D E F")
        self.assertEqual(kept(LONG, WEAK, short), set(RULES))
        self.assertEqual(kept(LONG, WEAK, short, RIVAL, (3, "E F X")), {"exclusive"})
        self.assertEqual(kept(LONG, WEAK, RIVAL, (1, "A B X")), {"exclusive"})

    def test_richer_evidence_or_first_stage_rejection_stays_unchanged(self):
        strong = (1, "A B C D P Q R S")
        self.assertEqual(kept("A B C D E F G H", strong), set(RULES))
        self.assertFalse(kept(LONG, WEAK, (2, "A B X"), (3, "B C X")))
        self.assertFalse(kept(LONG, WEAK, (2, "C D E")))

    def test_no_correct_calls_means_an_undefined_loss_rate(self):
        result = assess(blank(RULES))
        self.assertEqual(result["costs"]["weak"]["breaches"], {5: None, 10: None})

    def test_cannot_lose_a_correct_answer_that_beats_the_alert(self):
        counts = blank(RULES)
        counts["exclusive"]["correct_on_induced"] = 1
        with self.assertRaisesRegex(ValueError, "winner"):
            assess(counts)
