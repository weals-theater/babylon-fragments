"""Invented three-line passages for BF-21."""
import unittest
from unittest.mock import patch

from short_neighbors import Panel, prepare
from tablet_readings import features
from two_sided_context import classify, evaluate, summarize
from xi_split import Reading


def pairs(text):
    return features(text.split())


LEFT, RIGHT, OTHER = pairs("L M"), pairs("R S"), pairs("X Y")
QUERY = LEFT, RIGHT


class TwoSidedTests(unittest.TestCase):
    def test_evidence_cannot_be_pooled_across_copies(self):
        split = classify(QUERY, [(LEFT, OTHER), (OTHER, RIGHT)])
        self.assertTrue(split["complete_either"])
        self.assertTrue(split["full_failure"])
        self.assertFalse(split["both"])
        gaps = classify(QUERY, [(LEFT, None), (None, RIGHT)])
        self.assertFalse(gaps["both"])
        self.assertTrue(gaps["unknown"])

    def test_one_confirming_copy_survives_an_incomplete_alternative(self):
        result = classify(QUERY, [(None, OTHER), QUERY])
        self.assertTrue(result["both"])
        self.assertFalse(result["complete"])
        self.assertFalse(result["partial_mismatch"])
        self.assertFalse(result["unknown"])

    def test_incomplete_evidence_is_not_automatically_a_mismatch(self):
        partial = classify(QUERY, [(None, OTHER), (LEFT, OTHER)])
        self.assertTrue(partial["partial_mismatch"])
        self.assertFalse(partial["full_failure"])
        open_copy = classify(QUERY, [(None, RIGHT), (LEFT, OTHER)])
        self.assertTrue(open_copy["unknown"])
        self.assertFalse(open_copy["partial_mismatch"])
        self.assertTrue(classify(QUERY, [(None, None)])["unknown"])
        self.assertEqual(classify(QUERY, []), {})

    def test_direction_and_threshold_controls(self):
        reverse = classify(QUERY, [(RIGHT, LEFT)])
        self.assertFalse(reverse["either"])
        self.assertTrue(reverse["reversed"])
        wide = pairs("L M N"), pairs("R S T")
        self.assertTrue(classify(wide, [wide])["both_two"])
        mixed = classify(wide, [(LEFT, wide[1])])
        self.assertTrue(mixed["either_two"])
        self.assertTrue(mixed["both"])
        self.assertFalse(mixed["both_two"])

    @patch("xi_split.bf06.literal", new=lambda word: [word["type"]])
    def test_witness_exclusions_cover_centers_and_short_neighbors(self):
        def line(witness, n, text):
            number = dict(type="LineNumber", number=n, prefixModifier=None,
                          suffixModifier=None, hasPrime=False)
            r = dict(manuscriptId=witness, labels=["i"], paratext=[], omittedWords=[],
                     line=dict(lineNumber=number, content=[dict(type=s) for s in text]))
            return dict(variants=[dict(manuscripts=[r])])

        data = dict(manuscripts=[dict(id=i, provenance=str(i), type="Library") for i in (1, 2)],
                    lines=[line(1, 1, "PQ"), line(1, 2, "ABC"), line(2, 1, "XYZ")])
        panel = prepare(data, exclude=[1])
        self.assertEqual([r.row for r in panel.centers], [2])
        self.assertEqual(set(panel.context), {(2, 0, 0)})

    def test_invalid_exclusion_stops_preparation(self):
        with self.assertRaisesRegex(ValueError, "exclusions"):
            prepare(dict(manuscripts=[], lines=[]), exclude=[1])

    def test_paired_success_needs_the_correct_call_to_survive(self):
        # The correct reading wins 3 to 2. The rival gains exclusivity on deletion.
        def passage(row, copy, text, last):
            def reading(offset, signs):
                return Reading((row + offset, 0, copy), (copy,), tuple(signs), False)
            return reading(-1, "LM"), reading(0, text), reading(1, last)

        passages = [passage(1, 0, "ABCD", "RS"), passage(1, 1, "ABCD", "RS"),
                    passage(4, 1, "ABC", "XY")]
        centers = [m for _, m, _ in passages]
        context = {r.key: r for triplet in passages for r in triplet}
        links = {m.key: (p.key, n.key) for p, m, n in passages}
        empty = Panel([], {}, {})
        result = evaluate(Panel(centers, context, links), empty)
        self.assertEqual(result["paired"], dict(opportunities=1, either=0, both=1))
        self.assertEqual(result["counts"]["induced"]["full_failure"], 1)
        del context[passages[0][2].key]
        reduced = evaluate(Panel(centers, context, links), empty)
        self.assertEqual(reduced["paired"]["both"], 0)
        total = summarize([result, reduced])
        self.assertEqual(total["paired"], dict(opportunities=2, either=0, both=1))
        self.assertEqual(total["counts"]["correct"]["baseline"], 4)
