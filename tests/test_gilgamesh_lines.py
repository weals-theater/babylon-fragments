"""Synthetic failure cases for BF-06. No real readings or labels."""
from pathlib import Path
import unittest

import gilgamesh_lines as pilot


def token(kind, value, **fields):
    return dict(type=kind, value=value, cleanValue=value, erasure="NONE",
                enclosureType=[], **fields)


def word(value):
    part = token("Reading", value, flags=[], modifiers=[],
                 nameParts=[token("ValueToken", value)])
    return token("Word", value, language="AKKADIAN", normalized=False, parts=[part],
                 hasOmittedAlignment=False, hasVariantAlignment=False)


class TestLineLocation(unittest.TestCase):
    def test_uncertain_nested_or_supplied_cannot_bridge(self):
        self.assertEqual(pilot.literal(word("A₃")), ["A₃"])
        for fault in ("marked", "broken", "normalized"):
            w = word("Q")
            if fault == "marked":
                w["parts"][0]["flags"] = ["?"]
            elif fault == "broken":
                w["parts"][0]["nameParts"][0]["enclosureType"] = ["BROKEN_AWAY"]
            else:
                w["normalized"] = True
            self.assertEqual(pilot.literal(w), ["?"])
            self.assertFalse(pilot.features(["A", *pilot.literal(w), "B"]))

    def test_complex_sign_rejects_entire_word(self):
        w = word("A")
        w["value"] = w["cleanValue"] = "A-B"
        w["parts"] += [token("Joiner", "-"), word("B")["parts"][0]]
        self.assertEqual(pilot.literal(w), ["A", "B"])
        w["parts"][2]["type"] = "Determinative"
        self.assertEqual(pilot.literal(w), ["?"])

    def test_family_and_no_matching_across_related_pieces(self):
        m = dict(provenance="X", period="Y")
        a, b = [pilot.family(dict(m, siglumDisambiguator=s)) for s in ("3a", "3b")]
        self.assertEqual(a, b)
        f = pilot.features("A B C".split())
        self.assertEqual(pilot.evaluate([(a, 1, f), (b, 1, f)], [], 2)["n"], 0)

    def test_tie_with_target_becomes_false_alert_if_removed(self):
        f = pilot.features("A B C".split())
        result = pilot.evaluate([("a", 1, f), ("b", 1, f), ("c", 2, f)], [], 2)
        self.assertEqual(result["n"], 2)
        self.assertEqual(result["tie_includes_target"], 2)
        self.assertEqual(result["absent_unique"], 2)
        self.assertEqual(result["correct"], 0)
        self.assertEqual(result["tie_then_alert"], 2)
        self.assertEqual(result["wrong_then_alert"], 0)

    def test_more_pairs_at_wrong_location_before_removal(self):
        lo, hi = [pilot.features(x.split()) for x in ("A B C", "A B C D")]
        result = pilot.evaluate([("a", 1, hi), ("b", 1, lo), ("c", 2, hi)], [], 2)
        self.assertEqual(result["wrong_then_alert"], 1)
        self.assertEqual(result["tie_then_alert"], 1)
        self.assertEqual(result["absent_unique"], 2)

    def test_distinct_rows_and_single_reading_maximum(self):
        self.assertEqual(pilot.top_rows([1, 1, 2], [2, 2, 1], 2), {1})
        self.assertEqual(pilot.top_rows([1, 1], [1, 1], 2), set())
        self.assertEqual(pilot.top_rows([], [], 2), set())
        self.assertEqual(len(pilot.features("A B A B".split())), 2)

    def test_absent_work_excludes_group_and_preserves_gaps(self):
        edition = {"manuscripts": [{"museumNumber": dict(prefix="X", number="1", suffix="")}]}
        example = dict(witness="Y", group="Z", chapter="W",
                       lines=[["A", "", "B", "C"], ["B", "C", "D"]])
        pool, stats = pilot.wrong_works(edition, {"passages": [
            dict(example, group="X.1"), dict(example, witness="X.1"), example]})
        self.assertEqual(stats["passages"], 1)
        self.assertEqual(pool, [pilot.features(["B", "C", "D"])])

    def test_snapshot_mismatch_stops_run(self):
        with self.assertRaises(ValueError):
            pilot.read_snapshot(Path(__file__), "0" * 64)
