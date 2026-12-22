"""BF-11 tests use invented scores, readings and locations."""
from collections import Counter
from fractions import Fraction
from itertools import combinations
import unittest

from pool_size import (check_baselines, expectations, outside, row_maxima,
                       score_pool)
from xi_split import Reading


def enumerate_choices(pool, size):
    """Count outcomes by inspecting every subset without using the formula."""
    counts = Counter()
    for subset in combinations(pool, size):
        counts["subsets"] += 1
        score = max((s for _, s, _ in subset), default=0)
        top = [(row, flag) for row, s, flag in subset if s == score]
        if score >= 2 and len({row for row, _ in top}) == 1:
            counts["alerts"] += 1
            counts["kept"] += any(flag for _, flag in top)
    return tuple(Fraction(counts[k], counts["subsets"]) for k in ("alerts", "kept"))


class SizeTests(unittest.TestCase):
    def test_equal_rows_can_become_unique_after_thinning(self):
        pool = [(1, 2, True), (2, 2, False), (3, 0, False)]
        self.assertEqual(expectations(pool, 3), (0, 0))
        self.assertEqual(expectations(pool, 2), (Fraction(2, 3), Fraction(1, 3)))

    def test_lower_support_at_same_row_does_not_rescue_best_reading(self):
        pool = [(0, 3, False), (0, 2, True)]
        self.assertEqual(row_maxima(pool), [(0, 3, False)])
        self.assertEqual(expectations(pool, 2), (1, 0))
        self.assertEqual(expectations(pool, 1), (1, Fraction(1, 2)))

    def test_equal_readings_at_one_location_can_share_a_win(self):
        pool = [(7, 2, False), (7, 2, True)]
        self.assertEqual(row_maxima(pool), [(7, 2, True)])
        self.assertEqual(expectations(pool, 2), (1, 1))

    def test_every_size_matches_exhaustive_enumeration(self):
        pool = [(0, 0, False), (1, 2, True), (1, 3, False), (2, 3, True),
                (3, 4, True), (3, 4, False), (4, 4, False), (5, 0, False)]
        for items in (pool, row_maxima(pool)):
            for k in range(len(items) + 1):
                with self.subTest(n=len(items), k=k):
                    self.assertEqual(expectations(items, k), enumerate_choices(items, k))

    def test_no_items_and_bad_sizes(self):
        self.assertEqual(expectations([], 0), (0, 0))
        for size in (-1, 1):
            with self.assertRaises(ValueError):
                expectations([], size)

    def test_gap_and_nonhit_stay_in_the_sampling_frame(self):
        query = ("A", "B", "C", "D")
        pool = [Reading((i, 0, 0), ("X",), tuple(line.split()), False)
                for i, line in enumerate(("A ? B C", "A B ? C D", "B C D"))]
        scored = score_pool(query, pool)
        self.assertEqual(scored, [(0, 0, False), (1, 2, True), (2, 2, False)])
        self.assertEqual(expectations(scored, 1), (Fraction(2, 3), Fraction(1, 3)))

    def test_remove_all_target_copies_before_matching_sizes(self):
        def reading(row, origin, stem):
            return Reading((row, 0, 0), (origin, "P", stem), ("A", "B", "C"), False)

        q = reading(0, "A", 1)
        same_place = reading(3, "A", 2)
        outside_place = reading(4, "B", 1)
        pool = [q, reading(0, "B", 1), reading(0, "C", 1), reading(2, "A", 1),
                same_place, outside_place]
        self.assertEqual(outside(q, pool, False), [same_place, outside_place])
        self.assertEqual(outside(q, pool, True), [outside_place])

    def test_missing_control_stops_run(self):
        with self.assertRaisesRegex(ValueError, "BF-10"):
            check_baselines(Counter(n=106, family=24, family_kept=14, provenance=18,
                                    provenance_kept=10, other_work=16, other_kept=5), 42)
