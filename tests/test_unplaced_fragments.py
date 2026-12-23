"""Invented records only. Blank metadata never establishes novelty."""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from unplaced_fragments import (checked, control, line_pairs, retained,
                                screen, shortlist, tier)


def record(key, text, **fields):
    data = dict(_id=key, atf=text, genres=[], publication="", editedInOraccProject="",
                traditional_reference=[], notes={"text": ""}, introduction={"text": ""})
    return {**data, **fields}


AB = "1. a-ba-ta-sa\n2. la-mi-ku"
BA = "1. la-mi-ku\n2. a-ba-ta-sa"
ONE = "1. a-ba-ta-sa-la-mi-ku"


class UnplacedTests(unittest.TestCase):
    def test_duplicate_ids_and_mismatched_exclusions_fail_closed(self):
        a, b = record("a", AB), record("b", BA)
        self.assertEqual(retained([a, a, b], {"a"}), {"b": b})
        for excluded in (set(), {"a", "c"}):
            with self.assertRaises(ValueError):
                retained([a, a, b], excluded)

    def test_pinned_file_checked_as_bytes(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / "sample"
            path.write_bytes(b"test\n")
            self.assertEqual(checked(path, sha256(b"test\n").hexdigest()), b"test\n")
            with self.assertRaises(ValueError):
                checked(path, sha256(b"test").hexdigest())

    def test_tier_is_based_on_raw_fields_even_with_a_description(self):
        r = record("a", AB, description="Already published.")
        self.assertEqual(tier(r), "bare")
        self.assertEqual(tier(dict(r, genres=["example"])), "genre")
        for field in ("publication", "editedInOraccProject", "traditional_reference",
                      "notes", "introduction"):
            value = {"text": "note"} if field in ("notes", "introduction") else " "
            self.assertEqual(tier(dict(r, **{field: value})), "other")

    def test_partition_counts_each_pair_once_and_keeps_all_ties_visible(self):
        docs = [record("c", AB, publication="c"), record("b", AB, genres=["test"]),
                record("a", AB), record("d", AB, publication="d")]
        report = screen({d["_id"]: d for d in docs})
        for key, expected in (("bare", 3), ("genre", 2), ("other", 1)):
            bucket = report[key]
            self.assertEqual((bucket["forward_only"], bucket["windows"]), (expected, expected))
            self.assertEqual(bucket["primary"]["tied"], expected)
            self.assertEqual(bucket["records"][0]["pair_scores"], [(1, 1, 3), (2, 2, 2)])

    def test_reversed_window_prevents_primary_review(self):
        a = record("a", AB)
        b = record("b", AB + "\n$ ruling\n" + BA)
        result = screen({"a": a, "b": b})["bare"]
        self.assertEqual((result["both"], result["forward_only"]), (1, 0))
        self.assertEqual(result["records"], [])

    def test_single_and_adjacent_hits_are_not_reviewed_twice(self):
        text = ONE + "\n2. ra-ma-tu"
        result = screen({"a": record("a", text), "b": record("b", text),
                         "c": record("c", ONE)})["bare"]
        self.assertEqual((result["singles"], result["single_only"]), (3, 2))
        self.assertEqual([r["run"] for r in result["records"]], [7, 7, 7])
        self.assertEqual(result["records"][0]["pair_scores"], [(1, 1, 6), (2, 2, 2)])

    def test_boundary_includes_the_excluded_ties_and_id_order_is_stable(self):
        scores = {"z": 4, "c": 6, "b": 6, "a": 6}
        kept, stats = shortlist(scores, 2)
        self.assertEqual(kept, ["a", "b"])
        self.assertEqual(stats, dict(eligible=4, tied=3, tied_kept=2))
        self.assertEqual(shortlist(scores, 0)[0], [])
        self.assertEqual(shortlist({}, 2)[1]["tied"], 0)

    def test_pair_scores_and_control_runs_break_at_damage(self):
        self.assertEqual(line_pairs([("a", "b"), ("c", "d")]), {("a", "b"), ("c", "d")})
        a = dict(witness="a", group="x", chapter="A", lines=[list("abcdef")])
        b = dict(witness="b", group="y", chapter="B", lines=[list("abcdef")])
        self.assertEqual(control([a, b])["singles"], 1)
        self.assertEqual(control([a, dict(b, lines=[list("abc") + [""] + list("def")])])["singles"], 0)
        for change in (dict(chapter="A"), dict(group="x"), dict(witness="x"), dict(group="a")):
            self.assertEqual(control([a, dict(b, **change)])["comparisons"], 0)

    def test_controls_do_not_bridge_missing_rows_or_passages(self):
        a = dict(witness="a", group="x", chapter="A", lines=[list("abc"), list("def")])
        b = dict(witness="b", group="y", chapter="B", lines=a["lines"])
        self.assertEqual(control([a, b])["forward"], 1)
        self.assertEqual(control([a, dict(b, lines=[list("abc"), [], list("def")])])["forward"], 0)
        parts = [dict(b, lines=[line]) for line in b["lines"]]
        self.assertEqual(control([a] + parts)["forward"], 0)
