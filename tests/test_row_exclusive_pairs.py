"""Invented readings and labels only."""
import unittest

from row_exclusive_pairs import Decision, check_baseline, decide, describe, evaluate
from xi_split import Reading


def choose(query, *pool):
    return decide(query.split(), [(r, text.split()) for r, text in pool])


class RecurringPairTests(unittest.TestCase):
    def test_one_pair_matches_below_cutoff_can_explain_a_unique_winner(self):
        query = "A B ? C D".split()
        pool = [(0, query), (1, "A B X".split()), (2, "Y C D".split())]
        result = decide(query, pool)
        self.assertEqual(result, Decision(0, 2, ((2, 2),)))
        self.assertFalse(result.kept)
        case = describe(query, pool, result)
        self.assertEqual(case["next_row_score"], 1)
        self.assertEqual(case["longest_runs"], [2])

    def test_copies_and_repeats_at_one_row_leave_a_pair_exclusive(self):
        got = choose("A B C", (1, "A B C"), (1, "A B C B C"),
                     (2, "A B D"), (2, "A B E"))
        self.assertEqual(got.row_counts, ((1, 2), (1, 2)))
        self.assertTrue(got.kept)

    def test_gap_on_either_side_blocks_a_match_and_cannot_inflate_frequency(self):
        self.assertEqual(choose("A ? B C", (1, "A B C")), Decision())
        self.assertEqual(choose("A B C", (1, "A ? B C")), Decision())
        got = choose("A B C", (1, "A B C"), (2, "A ? B C D"))
        self.assertEqual(got.row_counts, ((1, 2),))

    def test_only_a_top_reading_can_supply_the_exclusive_pair(self):
        pool = [(1, "A B C D"), (2, "A B C"), (3, "C D X")]
        lower = choose("A B C D E", *pool, (1, "C D E"))
        self.assertEqual(lower, Decision(1, 3, ((2, 2, 2),)))
        self.assertFalse(lower.kept)
        equal = choose("A B C D E", *pool, (1, "B C D E"))
        self.assertTrue(equal.kept)

    def test_neither_ties_nor_partial_readings_create_a_winner(self):
        self.assertEqual(choose("A B C D", (1, "A B C"), (2, "B C D"),
                                (3, "A B X")), Decision(score=2))
        self.assertEqual(choose("A B C", (1, "A B X"), (1, "Y B C")), Decision())

    def test_withdrawal_can_make_a_false_pair_look_exclusive(self):
        def reading(row, origin, text):
            return Reading((row, 0, 0), (origin,), tuple(text.split()), False)

        data = [reading(0, "P", "A B C D"), reading(1, "P", "A B Z"),
                reading(0, "Q", "A B C D"), reading(0, "R", "A B C D"),
                reading(2, "Q", "A B C"), reading(3, "Q", "B C X")]
        result = evaluate(data, [(0, "A B C".split())])
        counts = result["by_provenance"]["P"]
        self.assertEqual(counts["present"]["queries"], 1)
        self.assertEqual(counts["present"]["correct"], 1)
        self.assertEqual(counts["missing_row"]["wrong"], 1)
        self.assertEqual(counts["missing_row"]["wrong_removed"], 0)
        self.assertEqual(result["first_missing_row_alerts"]["kept"]["row_counts"],
                         ((1, 2),))
        self.assertEqual(counts["missing_work"]["wrong"], 1)
        with self.assertRaisesRegex(ValueError, "baseline"):
            check_baseline(result)
