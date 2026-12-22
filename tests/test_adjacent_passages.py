"""Invented rows only. No text or reference answers from the corpus."""
import tempfile
from pathlib import Path
from random import Random
import unittest

import adjacent_passages as ap


class TestPassages(unittest.TestCase):
    def test_barrier_at_each_damaged_or_unreadable_word(self):
        for middle in ("[b c] d-e?", "a-[b]-c", "x", "X", "a#", "b!", "7", "{d}ab", "b..."):
            with self.subTest(middle=middle):
                runs, why = ap.parse_body(f"%sb a₂-B {middle} a.b")
                self.assertEqual((runs, why), ((("a₂", "B"), ("a", "b")), "usable"))
                self.assertFalse(ap.grams(runs, 3))
        for bad in ("a b] c", "[a [b] c]", "[a b c", "a b (c)", "a %sb c", "a b |c|"):
            self.assertFalse(ap.parse_body(bad)[0])

    def test_structural_breaks_and_missing_lines(self):
        for stop in ("@reverse", "$ ruling", "", "2. [a b]", "2. |a|"):
            rows, blocks, counts = ap.parse({"A": f"1. a b c\n{stop}\n3. b c d"})
            self.assertNotIn(("A", 1, 3), ap.windows(blocks))
        _, blocks, counts = ap.parse({"A": "1. a b c\n#note: foo\n// Text\n2. b c d"})
        self.assertEqual(list(ap.windows(blocks)), [("A", 1, 4)])
        self.assertEqual(counts["metadata"], 2)
        with self.assertRaises(ValueError):
            ap.parse({"A": "unclear markup"})

    def test_direction_distinctness_and_counting(self):
        docs = {"A": "1. a b c d\n2. c d e f", "B": "1. c d e f\n2. a b c d",
                "C": "1. a b c d\n2. c d e f"}
        rows, blocks, _ = ap.parse(docs)
        feats = ap.triplet_index(rows)
        self.assertEqual(ap.scan(feats, ap.windows(blocks)), {("A", "C"): {(1, 2, 1, 2)}})
        self.assertEqual(set(ap.scan(feats, ap.windows(blocks), True)),
                         {("A", "B"), ("B", "C")})
        for second in ("a b c", "c b a"):
            rows, blocks, _ = ap.parse(dict.fromkeys("AB", f"1. a b c\n2. {second}"))
            self.assertFalse(ap.scan(ap.triplet_index(rows), ap.windows(blocks)))

    def test_repeat_can_pass_both_directions(self):
        rows, blocks, _ = ap.parse(dict.fromkeys("AB", "1. a b c d\n2. a b c d"))
        for reverse in (True, False):
            self.assertEqual(ap.scan(ap.triplet_index(rows), ap.windows(blocks), reverse),
                             {("A", "B"): {(1, 2, 1, 2)}})

    def test_single_extends_before_diversity_check(self):
        rows, _, _ = ap.parse({"A": "1. a-b-c a-b-c d", "B": "2. a b c a b c d",
                               "C": "1. a b c a b c", "D": "1. a b c x a b c d"})
        self.assertEqual(ap.single_line(rows), {("A", "B"): (7, (1, 1, 1, 1, 1, 1))})

    def test_shuffle_keeps_slots_and_is_reproducible(self):
        blocks = {"A": [1, 2, None, 4, 5, 6, None, 8]}
        x = list(ap.windows(blocks, Random(42)))
        self.assertEqual(x, list(ap.windows(blocks, Random(42))))
        self.assertEqual(len(x), 3)
        self.assertEqual(x[1][2], x[2][1])
        self.assertNotIn(None, {n for _, a, b in x for n in (a, b)})

    def test_wrong_blob_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            file = Path(folder) / "input.json"
            file.write_text("[]")
            with self.assertRaisesRegex(ValueError, "Wrong input"):
                ap.load(file)
