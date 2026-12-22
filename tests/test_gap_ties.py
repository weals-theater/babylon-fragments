"""Invented sign sequences, locations and manuscript groups only."""
from collections import Counter
import unittest

from gap_ties import Trial, compare, describe, masks, outcome, panel, row_scores
from xi_split import Reading


def reading(text, row=0, origin="A"):
    return Reading((row, 0, 0), (origin,), tuple(text.split()), False)


def trial(text, *references, target=None):
    q = reading(text)
    pool = [(i, line.split()) for i, line in enumerate(references)]
    return Trial(q, pool, target, row_scores(q.tokens, pool))


class GapTests(unittest.TestCase):
    def test_three_way_tie_collapses_without_new_evidence(self):
        case = trial("A B C D E F G", "B C D", "D E F", "A B ? F G")
        self.assertEqual(case.original, {0: 2, 1: 2, 2: 2})
        self.assertEqual(outcome(case.original, None), "tie")
        masked = tuple("A B C ? E F G".split())
        self.assertIn(masked, list(masks(case.query.tokens)))
        scores = row_scores(masked, case.pool)
        self.assertEqual(scores, {2: 2})
        self.assertEqual(outcome(scores, None), "wrong")
        self.assertEqual(describe(case, masked, scores)["other_leaders_after"], [1, 1])

    def test_existing_gaps_stay_in_place_and_block_neighbouring_masks(self):
        q = tuple("A B ? C D E ? ? F G".split())
        self.assertEqual(list(masks(q)), [tuple("A B ? C ? E ? ? F G".split())])
        self.assertFalse(row_scores(q, [(0, "B C D".split()), (1, "C ? D E".split())]))
        self.assertEqual(compare([trial("A B ? C D", "A B C D")])["maskable"], 0)

    def test_masks_that_destroy_all_support_still_count(self):
        result = compare([trial("A B C", "A B C", target=0)])
        self.assertEqual(result["masks_below_two_pairs"], 1)
        self.assertEqual(result["transitions"], {"correct_to_below": 1})

    def test_several_bad_masks_count_as_one_reading_and_middle_is_lower(self):
        case = trial("A B C D E F", "A B C", "C D E")
        result = compare([case])
        self.assertEqual(result["transitions"], {"tie_to_wrong": 3, "tie_to_below": 1})
        self.assertEqual(result["lower_middle"], {"tie_to_below": 1})
        self.assertEqual(result["tie_to_wrong_at_original_score"], 3)
        self.assertEqual(result["susceptible"], 1)
        self.assertEqual(result["affected_query_rows"], 1)

    def test_related_readings_and_every_target_copy_are_excluded(self):
        q = reading("A B C D E")
        data = [q, reading("A B C D E", 1), reading("A B C D E", 0, "B"),
                reading("A B C D E", 0, "C"), reading("A B C", 2, "C"),
                reading("C D E", 3, "B")]
        arms = panel(data, [(0, "A B C".split())])
        self.assertEqual(arms["present"][0].original, {0: 4, 2: 2, 3: 2})
        absent = arms["missing_row"][0]
        self.assertEqual(absent.original, {2: 2, 3: 2})
        self.assertEqual(compare([absent])["susceptible"], 1)
        other = arms["missing_work"][0]
        self.assertEqual(outcome(other.original, other.target), "wrong")

    def test_copies_neither_pool_nor_vote_and_repeats_can_preserve_a_pair(self):
        pool = [(0, "A B X".split()), (0, "Y B C".split()),
                (1, "A B C".split()), (1, "A B C".split())]
        q = tuple("A B A B C".split())
        masked = next(masks(q))
        self.assertEqual(row_scores(masked, pool), {1: 2})

    def test_increasing_a_score_would_invalidate_the_comparison(self):
        case = trial("A B C D E", "C D E")
        with self.assertRaisesRegex(ValueError, "cannot add evidence"):
            compare([case._replace(original=Counter())])
