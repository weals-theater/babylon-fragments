"""Invented symbols, rows and groups only."""
from fractions import Fraction
import unittest
from unittest.mock import patch

from exclusivity_withdrawal import Audit, audit, evaluate
from row_exclusive_pairs import Decision
from xi_split import Reading


def check(query, omitted, *records):
    return audit(query.split(), [(row, s.split()) for row, s in records], omitted)


class WithdrawalTests(unittest.TestCase):
    def test_remove_all_copies_and_count_a_productive_deletion_once(self):
        winner, result = check("A B C", 0, (0, "A B C"), (0, "A B C"),
                               (1, "A B C"), (2, "X Y Z"))
        self.assertEqual(winner.row, 1)
        self.assertEqual(result, Audit(False, True, 1, 2))
        self.assertEqual(result.expected, Fraction(1, 2))

    def test_below_cutoff_rivals_and_zero_overlap_rows_count(self):
        _, result = check("A B C", 0, (0, "X Y Z"), (1, "A B C"),
                          (2, "A B X"), (2, "A B Y"), (3, "X B C"))
        self.assertEqual(result, Audit(False, False, 2, 3))
        self.assertEqual(result.expected, Fraction(2, 3))

    def test_several_rival_rows_prevent_a_gain(self):
        _, result = check("A B C", 0, (0, "A B C"), (1, "A B C"),
                          (2, "A B X"), (2, "X B C"))
        self.assertEqual(result, Audit(False, False, 0, 2))

    def test_gap_preserves_an_already_exclusive_pair(self):
        _, result = check("A B C", 0, (0, "A ? B C D"), (1, "A B C"))
        self.assertEqual(result, Audit(True, True, 0, 1))

    def test_only_top_readings_can_supply_evidence(self):
        refs = [(0, "A B C D"), (1, "A B C D"), (1, "B C D E")]
        self.assertEqual(check("A B C D E", 0, *refs)[1], Audit(True, True, 0, 1))
        refs[-1] = (1, "C D E")
        self.assertEqual(check("A B C D E", 0, *refs)[1], Audit(False, True, 1, 1))

    def test_ties_and_below_cutoff_cannot_gain(self):
        self.assertIsNone(check("A B C", 0, (1, "A B C"), (2, "A B C"))[1])
        self.assertIsNone(check("A B ? C", 0, (1, "A B C"))[1])

    def test_same_number_in_another_work_stays_available(self):
        def reading(row, origin, tokens):
            return Reading((row, 0, 0), (origin,), tuple(tokens.split()), False)

        readings = [reading(0, "X", "A B C"), reading(0, "Y", "A B C"),
                    reading(2, "Y", "A B C"), reading(3, "X", "A B C")]
        result = evaluate(readings, [(0, "A B C".split())])
        self.assertEqual(result["missing_row"]["gained"], 2)
        self.assertEqual(result["affected_rows"], 1)
        self.assertEqual(result["missing_work"]["frozen"], 2)
        self.assertEqual(result["missing_work"]["updated"], 2)
        self.assertEqual(result["missing_work"]["gained"], 0)

    def test_loss_of_exclusivity_fails_closed(self):
        with patch("exclusivity_withdrawal.decide", return_value=Decision(1, 2, ((2, 2),))):
            with self.assertRaisesRegex(ValueError, "disagree"):
                check("A B C", 0, (0, "D E F"), (1, "A B C"))
