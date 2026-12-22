"""Synthetic checks for the crossed XI comparison."""
import unittest
from unittest.mock import patch

from pair_support import Decision
from xi_split import (Reading, check_endpoint, collect, contrast, decision,
                      missing_work, spans, summary, trials)


def reading(row, index, origin, stem, tokens="A B C D", spanning=False):
    return Reading((row, 0, index), (origin, "period", stem), tuple(tokens.split()), spanning)


class EligibilityTests(unittest.TestCase):
    def test_split_keeps_lettered_pieces_together_and_provenance_is_stricter(self):
        a = reading(0, 0, "X", "1")
        b = reading(0, 1, "X", "1")
        c = reading(0, 2, "X", "2")
        self.assertEqual(trials([a, b], False), {})
        self.assertEqual(set(trials([a, b, c], False)), {a.key, b.key, c.key})
        self.assertEqual(trials([a, b, c], True), {})

    def test_drop_query_and_loss_of_only_counterpart_are_different(self):
        a = reading(0, 0, "X", "1")
        b = reading(0, 1, "Y", "1", "A B ? C D", spanning=True)
        before = trials([a, b], True)
        after = trials([a], True)
        delta = contrast(before, after, set(), {a.key})
        self.assertEqual((delta["excluded"], delta["no_counterpart"]), (1, 1))

    def test_nonquery_decoy_survives_removal_of_every_target_copy(self):
        q = reading(1, 0, "X", "1")
        a = reading(1, 1, "Y", "1")
        b = reading(1, 2, "Y", "2")
        decoy = reading(0, 0, "Y", "3", "A B C")
        result = trials([q, a, b, decoy], True)
        self.assertNotIn(decoy.key, result)
        self.assertEqual([d.row for d in result[q.key]], [1, 0])

    def test_screen_recognizes_in_word_breaks_and_columns(self):
        self.assertTrue(spans([{"type": "Word", "parts": [{"type": "InWordNewline"}]}]))
        for tag in ("Column", "LineBreak"):
            self.assertTrue(spans([{"type": tag}]))
        self.assertFalse(spans([{"type": "Divider"}]))

    def test_identity_precedes_exclusion_and_survives_duplicate_text(self):
        witness = dict(id=1, type="Library", provenance="X", period="P",
                       siglumDisambiguator="1a")
        def record(*items):
            return dict(manuscriptId=1, omittedWords=[], line=dict(content=items))
        records = [record(), record("A", "B", "C"), record("A", "B", "C")]
        data = dict(manuscripts=[witness], lines=[dict(variants=[
            dict(manuscripts=[]), dict(manuscripts=records)])])
        with patch("xi_split.bf06.literal", side_effect=lambda w: [w["type"]]):
            for rec in records:
                rec["line"]["content"] = [{"type": t} for t in rec["line"]["content"]]
            kept, audit = collect(data)
        self.assertEqual([r.key for r in kept], [(0, 1, 1), (0, 1, 2)])
        self.assertEqual(audit["empty"], 1)


class ComparisonTests(unittest.TestCase):
    def test_ties_below_and_different_wrong_rows_are_separate_decisions(self):
        k = (0, 0, 0)
        old = {k: (Decision(1, 2), Decision(None, 2))}
        new = {k: (Decision(2, 2), Decision())}
        diff = contrast(old, new, {k}, {k})
        self.assertEqual((diff["changed"], diff["absent_changed"]), (1, 1))
        self.assertEqual((diff["correct_gained"], diff["correct_lost"]), (0, 0))
        self.assertEqual(decision(Decision(0, 2)), decision(Decision(0, 3, True)))

    def test_a_tie_can_turn_into_a_unique_false_location(self):
        k = (0, 0, 0)
        tie, wrong = Decision(None, 2), Decision(1, 2)
        diff = contrast({k: (tie, tie)}, {k: (wrong, wrong)}, {k}, {k})
        self.assertEqual((diff["tie_to_wrong"], diff["alerts_gained"]), (1, 1))
        self.assertEqual(diff["alerts_lost"], 0)

    def test_identical_totals_can_hide_a_gain_and_a_loss(self):
        k, j = (0, 0, 0), (0, 0, 1)
        win, miss = (Decision(0, 2), Decision()), (Decision(), Decision())
        a, b = {k: win, j: miss}, {j: win, k: miss}
        keys = {k, j}
        self.assertEqual(summary(a, keys), summary(b, keys))
        diff = contrast(a, b, keys, keys)
        self.assertEqual((diff["correct_gained"], diff["correct_lost"]), (1, 1))

    def test_control_detects_swapped_queries_even_with_equal_total_hits(self):
        a = reading(0, 0, "X", "1")
        b = reading(0, 1, "Y", "1", "D E F G")
        swapped = [a._replace(tokens=b.tokens), b._replace(tokens=a.tokens)]
        with self.assertRaisesRegex(ValueError, "control changed"):
            missing_work({a.key, b.key}, [[a, b], swapped], [(0, a.tokens)])

    def test_stop_on_new_queries_or_changed_endpoint(self):
        with self.assertRaisesRegex(ValueError, "new query"):
            contrast({}, {(0, 0, 0): ()}, set(), set())
        with self.assertRaisesRegex(ValueError, "endpoint"):
            check_endpoint(summary({}, set()), (0, 0, 0, 0, 0, 1, 0, 0, 0))
