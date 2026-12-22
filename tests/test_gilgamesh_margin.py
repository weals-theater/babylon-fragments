"""Invented feature pairs for BF-07."""
import unittest

import gilgamesh_margin as margin


class TestMargin(unittest.TestCase):
    query = frozenset({("A", "B"), ("B", "C"), ("C", "D")})
    two = frozenset({("A", "B"), ("B", "C")})
    one = frozenset({("A", "B")})

    def test_subthreshold_runner_up_still_reduces_lead(self):
        pool = [(0, self.two), (1, self.one)]
        self.assertEqual(margin.choose(self.query, pool, 1), 0)
        self.assertIsNone(margin.choose(self.query, pool, 2))

    def test_distinct_positions_and_ties(self):
        same = [(0, self.query), (0, self.query), (1, self.one)]
        self.assertEqual(margin.choose(self.query, same, 2), 0)
        self.assertIsNone(margin.choose(self.query, same + [(2, self.query)], 1))

    def test_no_rival_and_absolute_threshold(self):
        self.assertIsNone(margin.choose(self.query, [], 1))
        self.assertIsNone(margin.choose(self.query, [(0, self.one)], 1))
        self.assertEqual(margin.choose(self.query, [(3, self.two)], 2), 3)

    def test_missing_answer_changes_runner_up(self):
        # Removing the target breaks the tie and leaves a single wrong answer.
        examples = [("A", 0, self.query), ("B", 0, self.query), ("C", 1, self.query)]
        counts, _ = margin.evaluate(examples, [], 2)
        self.assertEqual(counts["n"], 2)
        self.assertEqual(counts["abstain"], 2)
        self.assertEqual(counts["absent_alert"], 2)

    def test_overlapping_passages_share_only_the_same_work_and_row(self):
        passage = dict(witness="Y", group="Z", chapter="A", start=4,
                       lines=[["Q", "", "R"], ["A", "B", "C"]])
        rows = margin.control_rows({"manuscripts": []}, {"passages": [
            passage, dict(passage, start=5, lines=[passage["lines"][1]]),
            dict(passage, chapter="B")]})
        self.assertEqual([key for key, _ in rows], [("A", 5), ("A", 5), ("B", 5)])

    def test_exclude_related_witness_and_group_before_numbering_controls(self):
        edition = {"manuscripts": [{"museumNumber": dict(prefix="X", number="1", suffix="")}]}
        keep = dict(witness="Y", group="Z", chapter="A", start=4,
                    lines=[["Q", "", "R"], ["A", "B", "C"]])
        controls = {"passages": [dict(keep, witness="X.1", start=10),
                                 dict(keep, group="X.1", start=20), keep]}
        self.assertEqual(margin.control_rows(edition, controls), [(("A", 5), self.two)])

    def test_reject_drift_before_second_margin(self):
        with self.assertRaisesRegex(ValueError, "baseline"):
            margin.run({"manuscripts": [], "lines": []}, {"passages": []})
