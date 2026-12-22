"""Invented signs, rows and works for BF-16."""
import unittest

from false_alert_cost import Decision, blank, decide, held_out, select, tally


def choose(query, *refs):
    return decide(query.split(), [(row, s.split()) for row, s in refs])


class FilterTests(unittest.TestCase):
    def test_tie_and_below_cutoff_stay_silent(self):
        self.assertEqual(choose("A B C", (0, "A B C"), (1, "A B C")), Decision())
        self.assertEqual(choose("A B C", (0, "A B ? C")), Decision())

    def test_below_cutoff_rows_limit_the_margin_and_exclusivity(self):
        refs = [(1, "A B C"), (1, "A B C"), (2, "A B X")]
        hit = choose("A B C", *refs)
        self.assertEqual(hit.exclusive, {("B", "C")})
        self.assertNotIn("lead_two", hit.passed)
        self.assertNotIn("separate", hit.passed)
        self.assertEqual(choose("A B C", *refs, (3, "Z B C")).passed, {"raw"})

    def test_do_not_combine_exclusive_pairs_from_different_top_readings(self):
        hit = choose("A B C D", (1, "A B C"), (1, "B C D"), (2, "B C X"))
        self.assertEqual(len(hit.exclusive), 2)
        self.assertNotIn("two_exclusive", hit.passed)
        self.assertNotIn("separate", hit.passed)

    def test_short_top_reading_without_exclusivity_cannot_supply_coverage(self):
        hit = choose("A B C D E F", (1, "A B C"), (1, "D E F X Y Z"),
                     (2, "A B X"), (3, "B C Y"))
        self.assertIn("exclusive", hit.passed)
        self.assertNotIn("half_either", hit.passed)
        self.assertIn("third_query", hit.passed)

    def test_distinct_pairs_and_exact_cutoffs(self):
        hit = choose("A B C D E ? A B C", (0, "A B C"))
        self.assertIn("half_query", hit.passed)
        self.assertIn("lead_two", hit.passed)
        self.assertNotIn("three", hit.passed)
        longer = choose("A B C D E F G", (0, "A B C"))
        self.assertIn("half_either", longer.passed)
        self.assertIn("third_query", longer.passed)
        self.assertNotIn("three_or_half", longer.passed)
        three = choose("A B C D E F G H", (0, "A B C D"))
        self.assertNotIn("half_query", three.passed)
        self.assertIn("three_or_half", three.passed)

    def test_all_occurrences_matter_in_both_texts(self):
        repeated = "A B C ? A B"
        self.assertIn("separate", choose(repeated, (1, repeated)).passed)
        self.assertNotIn("separate", choose(repeated, (1, "A B C")).passed)
        self.assertNotIn("separate", choose("A B C", (1, repeated)).passed)

    def test_removing_just_one_of_two_rivals_is_insufficient(self):
        hit = choose("A B C", (1, "A B C"))
        counts = blank()
        tally(counts, 0, ["A B X".split()], Decision(), hit, Decision())
        self.assertEqual(counts["exclusive"]["stable"], 1)
        self.assertEqual(counts["exclusive"]["induced"], 0)

    def test_paired_success_and_unrelated_control_row_number(self):
        counts = blank()
        full = choose("A B C D", (0, "A B C D"), (1, "A B C"))
        absent = choose("A B C D", (1, "A B C"))
        control = choose("A B C D", (0, "A B C D"))
        tally(counts, 0, ["A B C D".split()], full, absent, control)
        self.assertEqual(counts["exclusive"]["induced"], 1)
        self.assertEqual(counts["three"]["spared"], 1)
        self.assertEqual(counts["three"]["correct_on_induced"], 1)
        self.assertEqual(counts["three"]["missing_work"], 1)


class SelectionTests(unittest.TestCase):
    def test_exact_cap_and_tie_breaks(self):
        train = blank()
        for row in train.values():
            row.update(correct=20, induced=7)
        self.assertEqual(select(train, 5), "exclusive")
        train["half_query"].update(correct=-1, induced=-2)
        train["third_query"].update(correct=-1, induced=-2)
        train["three"].update(correct=-2, induced=-3)
        self.assertEqual(select(train, 5), "half_query")
        self.assertEqual(select(train, 10), "three")
        train["third_query"].update(correct=1)
        self.assertEqual(select(train, 5), "third_query")

    def test_unseen_loss_does_not_change_selection(self):
        a, b = blank(), blank()
        a["exclusive"].update(correct=100, induced=4)
        a["half_query"].update(correct=95, induced=1)
        b["exclusive"].update(correct=100, induced=5)
        b["half_query"].update(correct=1, induced=0)
        folds = held_out({"A": a, "B": b, "empty": blank()}, 5)
        self.assertEqual(folds["selections"]["B"], {"rule": "half_query", "breach": True})
        self.assertEqual(folds["selections"]["A"]["rule"], "exclusive")
        self.assertIsNone(folds["selections"]["empty"]["breach"])
        self.assertEqual(folds["totals"]["correct"], 101)
