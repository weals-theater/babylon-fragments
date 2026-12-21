import json
import unittest
from pathlib import Path

from match import pairs, rank


class MatchTests(unittest.TestCase):
    def setUp(self):
        path = Path(__file__).resolve().parents[1] / "synthetic.json"
        case = json.loads(path.read_text(encoding="utf-8"))
        self.query = case["query"]
        self.candidates = case["candidates"]

    def test_reversed_order_ties_in_baseline(self):
        hits = rank(self.query, self.candidates)
        self.assertEqual([(h["id"], h["score"]) for h in hits],
                         [("A-reversed", 2), ("B-ordered", 2)])
        self.assertEqual(hits[0]["evidence"][0],
                         {"pair": ["X01", "X02"], "query_lines": [1],
                          "candidate_lines": [2]})

    def test_damage_and_line_boundaries_break_pairs(self):
        self.assertEqual(pairs(["A ? B", "C ? D"]), {})
        self.assertEqual(rank(self.query, {"D": self.candidates["D-gap-trap"]}, 1), [])

    def test_repeat_count_does_not_inflate_score(self):
        hit, = rank(self.query, {"C": self.candidates["C-formula"]}, 1)
        self.assertEqual(hit["score"], 1)
        self.assertEqual(hit["evidence"][0]["candidate_lines"], [1, 2])

    def test_abstention(self):
        self.assertEqual(rank(self.query, self.candidates, 3), [])
        self.assertEqual(rank(["? ?"], self.candidates), [])
        self.assertEqual(rank(self.query, {}), [])

    def test_reject_bad_inputs(self):
        with self.assertRaises(ValueError):
            pairs("A B")
        with self.assertRaises(ValueError):
            rank(self.query, self.candidates, 0)


if __name__ == "__main__":
    unittest.main()
