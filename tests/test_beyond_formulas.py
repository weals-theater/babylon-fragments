"""Invented fragments for the BF-37 formula screen."""
import unittest

from adjacent_passages import parse
from beyond_formulas import (body_rows, controls, ending_audit, focused, formula_types,
                             ordered, partition, rare_runs, vocabulary)


def copies(text):
    return {("A", 1): (tuple(text),), ("B", 1): (tuple(text),)}


class FormulaTests(unittest.TestCase):
    def test_mask_preserves_row_positions_across_rulings_and_comments(self):
        for heading in ("@colophon", "@date", "@seal 1", "@catchline"):
            with self.subTest(heading=heading):
                text = (f"1. a b c\n{heading}\n2. d e f\n$ ruling\n"
                        "#note: test\n3. g h i\n@column 2'\n4. j k l")
                rows, _, _ = parse({"A": text})
                masked = body_rows({"A": {"atf": text}}, rows)
                self.assertEqual(masked, {("A", 1): (tuple("abc"),), ("A", 3): (),
                                          ("A", 6): (), ("A", 8): (tuple("jkl"),)})

    def test_type_record_stays_masked_when_face_changes(self):
        text = "@colophon\n1. a b c\n@reverse?\n2. d e f"
        docs = {"Asb.example": text, "B": text}
        rows, _, _ = parse(docs)
        masked = body_rows({k: {"atf": v} for k, v in docs.items()}, rows)
        self.assertEqual(masked, {("Asb.example", 2): (), ("Asb.example", 4): (),
                                  ("B", 2): (), ("B", 4): (tuple("def"),)})

    def test_frequency_uses_distinct_witnesses_and_exact_readings(self):
        identity = dict(enumerate("aabcdef"))
        rows = {}
        for doc in identity:
            rows[doc, 1] = (tuple("abc"), tuple("ABC"))
            if doc < 6:
                rows[doc, 2] = (tuple("def"), tuple("def"), ("a₂", "b", "c"))
            if doc < 2:
                rows[doc, 3] = (tuple("ghi"),)
            if doc < 3:
                rows[doc, 4] = (tuple("Abc"),)
        self.assertEqual(vocabulary(rows, identity, {tuple("def")}),
                         {("a₂", "b", "c"), tuple("Abc")})

    def test_nonoverlapping_triplets_can_touch_but_cannot_share_a_sign(self):
        rows = copies("abcdefgh")
        self.assertFalse(rare_runs(rows, {tuple("abc"), tuple("cde")}))
        self.assertEqual(rare_runs(rows, {tuple("abc"), tuple("def")}),
                         {("A", "B"): (8, (1, 1, 1, 1, 1, 1))})

    def test_length_diversity_and_distinct_triplet_types_are_required(self):
        for text, allowed in (("abcdefg", ["abc", "def"]),
                              ("abccbaab", ["abc", "cba"]),
                              ("abcdabce", ["abc"])):
            with self.subTest(text=text):
                self.assertFalse(rare_runs(copies(text), set(map(tuple, allowed))))

    def test_shared_run_can_acquire_rare_evidence_after_its_first_eight_signs(self):
        rows = copies("abcdefghi")
        self.assertEqual(rare_runs(rows, {tuple("bcd"), tuple("ghi")}),
                         {("A", "B"): (9, (1, 1, 1, 1, 1, 1))})

    def test_a_longer_formula_does_not_hide_a_shorter_rare_alignment(self):
        rows = {("A", 3): (tuple("abcdefghijkl"), tuple("pqrstuvw")),
                ("B", 7): (tuple("abcdefghijkl"), tuple("opqrstuvw"))}
        self.assertEqual(rare_runs(rows, {tuple("pqr"), tuple("uvw")}),
                         {("A", "B"): (8, (3, 2, 1, 7, 2, 2))})

    def test_a_boundary_or_a_neighboring_row_cannot_complete_a_run(self):
        rows = copies("abcdefgh")
        rows["B", 1] = (tuple("abcd"), tuple("efgh"))
        rows["B", 2] = (tuple("abcd"),)
        rows["B", 3] = (tuple("efgh"),)
        self.assertFalse(rare_runs(rows, {tuple("abc"), tuple("fgh")}))

    def test_earliest_location_wins_a_tie_regardless_of_insertion_order(self):
        rows = {(doc, n): (tuple("abcdefgh"),) for doc in ("B", "A") for n in (7, 2)}
        self.assertEqual(rare_runs(rows, {tuple("abc"), tuple("fgh")}),
                         {("A", "B"): (8, (2, 1, 1, 2, 1, 1))})

    def test_only_type_records_and_shared_example_triplets_are_blocked(self):
        rows = {("Asb.z", 1): (tuple("abc"),), ("HS.452", 1): (tuple("defg"),),
                ("HS.453", 2): (tuple("efgh"),), ("B", 2): (tuple("abcde"),)}
        self.assertEqual(formula_types(rows), {tuple("abc"), tuple("efg")})

    def test_mask_cannot_join_the_flanking_lines(self):
        docs = {"A": "1. a b c\n@date\n2. x y z\n@reverse\n3. d e f",
                "B": "1. a b c\n2. d e f"}
        rows, blocks, _ = parse(docs)
        masked = body_rows({k: {"atf": v} for k, v in docs.items()}, rows)
        self.assertFalse(focused(masked, blocks, {tuple("abc"), tuple("def")})[0])

    def test_reverse_blocks_only_the_forward_route(self):
        x, y, z, lost = ("A", "B"), ("A", "C"), ("A", "D"), ("A", "E")
        original = ({x: [1], y: [1], z: [1, 2], lost: [1, 2, 3]}, {}, {})
        body = ({x: [1], y: [1], z: [1]}, {}, {x: (9,), y: (8,)})
        rare = ({x: [1], y: [1], z: [1]}, {y: [1], z: [1]}, {x: (9,), y: (8,)})
        stats, primary, secondary, top = partition({x, y, z, lost}, original, body, rare)
        self.assertEqual((primary, secondary, top), ({x}, {y}, [z]))
        self.assertEqual([stats[k] for k in ("no_body", "reversed", "reversed_with_single",
                                            "both", "single_only", "survivors")],
                         [1, 2, 1, 1, 1, 2])
        self.assertRaises(ValueError, partition, {x}, original, ({}, {}, {}), rare)

    def test_rank_prefers_more_windows_then_longer_runs_then_id(self):
        p, q, r, s = (("A", k) for k in "BCDE")
        hits = ({s: [1, 2], p: [1], q: [1], r: [1]}, {}, {r: (9,), q: (9,), p: (8,)})
        self.assertEqual(ordered([r, s, q, p], hits), [s, q, r, p])

    def test_control_exclusions_and_gaps(self):
        a = dict(witness="A", group="X", chapter=1, lines=[list("abcdefgh")])
        b = dict(a, witness="B", group="Y", chapter=2)
        self.assertEqual(controls([a, b], set())["singles"], 1)
        for override in (dict(group="A"), dict(witness="X"), dict(chapter=1),
                         dict(lines=[list("abcd") + [None] + list("efgh")])):
            self.assertFalse(controls([a, dict(b, **override)], set())["singles"])

    def test_post_review_check_keeps_row_boundaries_and_masks_only_slot_seven(self):
        first = "a b c d e f g h i"
        second = "j k l m n o p q r"
        joined = first + "\n" + second
        records = {"K.3683": {"signs": "x\n"*53 + "y " + joined},
                   "K.6552": {"signs": "x\n" + joined.replace("p", "z")},
                   "wrong": {"signs": joined.replace("h", "z")},
                   "gap": {"signs": first + "\n\n" + second},
                   "short": {"signs": joined[2:]},
                   "missing": {"signs": ""}}
        self.assertEqual(ending_audit(records),
                         dict(available=5, matches=[("K.3683", 54, 55), ("K.6552", 2, 3)]))
        records["K.6552"] = records["wrong"]
        self.assertRaises(ValueError, ending_audit, records)
