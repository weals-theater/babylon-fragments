"""Synthetic displays for the cross-work withdrawal check."""
import unittest
from unittest.mock import patch

from withdrawal_across_works import screen, study, summarize
from xi_split import Reading, collect


def edition(*witnesses):
    return dict(manuscripts=[dict(id=i, type="Library", provenance=origin,
                                  siglumDisambiguator=siglum)
                             for i, origin, siglum in witnesses], lines=[])


def reading(row, origin, tokens="A B C"):
    return Reading((row, 0, 0), (origin,), tuple(tokens.split()), False)


class PanelTests(unittest.TestCase):
    def test_provenance_does_not_require_a_numeric_siglum(self):
        data = edition((1, "X", "ᴬⅠ"), (2, "X", "Ⅱa"))
        with self.assertRaisesRegex(ValueError, "siglum"):
            collect(data)
        with self.assertRaisesRegex(ValueError, "provenance"):
            screen(edition((1, "", "A")))
        self.assertEqual(screen(data)[1]["library_witnesses"], 2)

    def test_quarantine_removes_whole_witness_without_renumbering(self):
        data = edition((1, "X", "ᴬⅠ"), (2, "Y", "Ⅱa"))
        records = [dict(manuscriptId=i, omittedWords=[],
                        line=dict(content=[dict(type=x) for x in "ABC"])) for i in [1, 2, 1]]
        data["lines"] = [dict(variants=[dict(manuscripts=records)])]
        with patch("xi_split.bf06.literal", side_effect=lambda item: [item["type"]]):
            kept, counts = screen(data, [1])
        self.assertEqual(kept, [Reading((0, 0, 1), ("Y",), ("A", "B", "C"), False)])
        self.assertEqual(counts["removed"]["excluded_witness"], 2)
        self.assertEqual(counts["records"], 3)

    def test_missing_exclusion_and_duplicate_ids_stop_the_run(self):
        with self.assertRaisesRegex(ValueError, "identifiers"):
            screen(edition((1, "X", "A")), [2])
        with self.assertRaisesRegex(ValueError, "identifiers"):
            screen(edition((1, "X", "A"), (1, "Y", "B")))

    def test_undefined_and_zero_are_distinct(self):
        sparse = study([reading(0, "X"), reading(1, "X")], [])
        self.assertEqual(sparse["no_counterpart"], 2)
        self.assertIsNone(sparse["gain_per_alert"])
        data = [reading(0, "X"), reading(0, "Y", "P Q R"), reading(1, "Y")]
        stable = study(data, [])
        self.assertEqual(stable["gain_per_alert"], "0")
        self.assertEqual(stable["gain_per_retained"], "0")
        summary = summarize({"sparse": sparse, "stable": stable})
        self.assertEqual((summary["works"], summary["with_alerts"], summary["with_gains"]),
                         (2, 1, 0))

    def test_two_directions_of_the_same_row_count_once(self):
        data = [reading(0, "X"), reading(0, "Y"), reading(1, "X"), reading(2, "Y")]
        result = study(data, [(0, "A B C".split())])
        self.assertEqual(result["missing_row"]["gained"], 2)
        self.assertEqual(result["affected_rows"], 1)
        self.assertEqual(result["missing_work"]["frozen"], 2)
        self.assertEqual(result["missing_work"]["gained"], 0)
        summary = summarize({"first": result, "second": result})
        self.assertEqual(summary["pooled"]["gained"], 4)
        self.assertEqual(summary["with_gains"], 2)
        self.assertEqual(summary["with_multiple_affected_rows"], 0)

    def test_two_affected_rows_from_one_work_still_count_as_one_work(self):
        data = [reading(i, group, signs) for i, signs in enumerate(["A B C", "D E F"])
                for group in ("X", "Y")]
        data.append(reading(3, "Y", "A B C ? D E F"))
        summary = summarize({"one": study(data, [])})
        self.assertEqual(summary["with_gains"], 1)
        self.assertEqual(summary["with_multiple_affected_rows"], 1)

    def test_control_change_stops_the_comparison(self):
        invalid = study([], [])
        invalid["missing_work"]["updated"] = 1
        with patch("withdrawal_across_works.bf13.evaluate", return_value=invalid):
            with self.assertRaisesRegex(ValueError, "invariant"):
                study([], [])
