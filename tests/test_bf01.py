import math
import unittest
from itertools import product

from bf01 import rarity, scores
from match import pairs, rank
from synthetic_study import Query, calibrate, evaluate, generate, review


class PassageTests(unittest.TestCase):
    def test_rarity_counts_documents_and_repeats_once(self):
        doc = pairs(["A B", "A B", "C D"])
        weights = rarity([doc, pairs(["C D"])])
        self.assertEqual(weights[("C", "D")], 0)
        self.assertAlmostEqual(weights[("A", "B")], math.log(1.5))
        result = scores(doc, doc, weights)
        self.assertAlmostEqual(result["rarity"], math.log(1.5))
        self.assertAlmostEqual(result["ordered"], math.log(1.5))

    def test_repetition_reversal_and_missing_lines(self):
        query = pairs(["A B", "A B", "C D"])
        for lines in (["A B", "A B"], ["C D", "A B"], ["A B", "", "C D"],
                      ["A B", "C ? D"], ["A B C D"]):
            doc = pairs(lines)
            weights = rarity([doc, {}])
            self.assertEqual(scores(query, doc, weights)["ordered"], 0)
        doc = pairs(["A B", "C D"])
        broken = pairs(["A B", "", "C D"])
        self.assertEqual(scores(broken, doc, rarity([doc, {}]))["ordered"], 0)

    def test_exhaustive_three_line_alignment(self):
        lines = ("", "A B", "B C", "A B C", "A ? C")
        weights = {("A", "B"): 2, ("B", "C"): 3}
        single = {line: set(pairs([line])) for line in lines}
        cases = list(product(lines, repeat=3))
        for query, ref in product(cases, repeat=2):
            expected = max((
                weights[a] + weights[b]
                for i, j in product(range(2), repeat=2)
                for a in single[query[i]] & single[ref[j]]
                for b in single[query[i + 1]] & single[ref[j + 1]]
                if a != b
            ), default=0)
            result = scores(pairs(list(query)), pairs(list(ref)), weights)
            self.assertEqual(result["ordered"], expected, (query, ref))

    def test_maximum_uses_distinct_pairs_and_preserves_positions(self):
        q = ["", "A B C", "A B D"]
        ref = ["A B C", "A B D"]
        weights = {("A", "B"): 10, ("B", "C"): 1, ("B", "D"): 3}
        result = scores(pairs(q), pairs(ref), weights)
        self.assertEqual(result["count"], rank(q, {"work": ref}, 1)[0]["score"])
        self.assertEqual(result["rarity"], 14)
        self.assertEqual(result["ordered"], 13)
        self.assertEqual(result["alignment"], (2, 1, ("A", "B"), ("B", "D")))


class DesignTests(unittest.TestCase):
    def test_calibration_counts_once_per_absent_query_including_ties(self):
        queries = {k: Query([], "", "") for k in range(10)}
        queries[10] = Query([], "W", "")
        row = {k: 1 for k in queries}
        row[0], row[10] = 3, 2
        table = {"W": row, "V": row.copy()}
        self.assertEqual(calibrate(queries, table), 2)
        row[1] = 3
        self.assertEqual(calibrate(queries, table), math.inf)
        with self.assertRaises(ValueError):
            calibrate({10: queries[10]}, table)

    def test_opaque_tie_break_does_not_consult_label(self):
        row = {"d": 0, "b": 1, "a": 1, "c": 2}
        self.assertEqual(review(row, {"b", "c"}, 1, 2), ({"a", "c"}, [1, 2]))
        self.assertEqual(review(row, {"a"}, 3), (set(), [0, 0]))

    def test_all_generated_counts_reproduce_original_matcher(self):
        for seed in (1927, 2026):
            refs, queries = generate(seed)
            counts = evaluate(seed)[1]["count"]
            for key, query in queries.items():
                expected = {h["id"]: h["score"]
                            for h in rank(query.lines, refs, minimum=1)}
                for work in refs:
                    self.assertEqual(counts[work][key], expected.get(work, 0))

    def test_splits_and_missingness(self):
        inventories = []
        for seed in (1927, 2026):
            refs, queries = generate(seed)
            self.assertEqual(len(refs), 8)
            self.assertEqual(len(queries), 480)
            self.assertEqual(sum(not q.target for q in queries.values()), 240)
            for work in refs:
                self.assertEqual(sum(q.target == work for q in queries.values()), 30)
            inventories.append({p for lines in refs.values() for p in pairs(lines)})
            def shape(q):
                return [(len(s.split()), s.count("?")) for s in q.lines]

            cases = list(queries.values())
            for pos, neg in zip(cases[::2], cases[1::2]):
                self.assertEqual(shape(pos), shape(neg))
        self.assertFalse(inventories[0] & inventories[1])
