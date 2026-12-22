from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from corpus_audit import audit, compare_rows, inspect, load, pair_slots


class SampleAudit(unittest.TestCase):
    def test_no_splicing(self):
        self.assertEqual(pair_slots([True, False, True]), 0)
        self.assertEqual(pair_slots([True, True, True]), 2)

    def test_preserve_trailing_blank_and_exclude_metadata(self):
        counts = inspect({"atf": "@side?\n1. A B\n// parallel\n#note: ?\n2. [...]",
                          "signs": "a b\n"})
        self.assertEqual(counts["candidate_rows"], 2)
        self.assertEqual(counts["question"], 0)
        self.assertEqual(counts["bracket"], 1)
        self.assertEqual(counts["empty_code_rows"], 1)
        self.assertEqual(counts["row_mismatch"], 0)
        self.assertEqual(counts["splitlines_mismatch"], 1)
        self.assertEqual(counts["either"], 0)

    def test_union_and_ruling(self):
        counts = inspect({"atf": "1. A B\n$ single ruling\n2. C D\n"
                                 "$ two lines missing\n@reverse\n1. E F",
                          "signs": "a b\nc d\ne f"})
        self.assertEqual(counts["neighbors"], 2)
        for key in ("heading", "gap", "both", "either", "pairable_either"):
            self.assertEqual(counts[key], 1)
        self.assertEqual(inspect({"atf": "1. A B\n2. C D", "signs": "a b"})["excluded"], 1)

    def test_reject_wrong_snapshot_and_duplicate_ids(self):
        with TemporaryDirectory() as directory:
            path = Path(directory) / "other.json"
            path.write_text("[]", encoding="utf-8")
            with self.assertRaises(ValueError):
                load(path)
        with self.assertRaises(ValueError):
            audit([{"_id": "a"}] * 2)

    def test_synthetic_mask_positions(self):
        rows = [["a"] * 9, ["b"] * 8, ["X", "c", "d", "e"], ["X", "d", "e"]]
        result = compare_rows(rows, rows)
        self.assertEqual([x["total"] for x in result.values()], [20, 18, 12, 8])
        self.assertEqual(result["strict"]["pair_slots"], [6, 0, 2, 0])
        self.assertEqual(result["screen"]["intact_rows"], 0)
        with self.assertRaises(ValueError):
            compare_rows(rows, rows[:3])
