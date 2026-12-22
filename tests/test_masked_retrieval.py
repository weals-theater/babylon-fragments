import tempfile
import unittest
from pathlib import Path

from masked_retrieval import (build_index, clean_row, components, evaluate, load,
                              parse, query, retrieve, windows)
from match import rank


def sample(key, **kwargs):
    return dict(_id=key, atf=key, signs=key, externalNumbers={}, **kwargs)


class MaskedRetrievalTests(unittest.TestCase):
    def test_strict_input(self):
        self.assertEqual(clean_row("3'. [...] aa-bb x CC.DD [...]",
                                   "ABZ1 ABZ2 X ABZ3 ABZ4"),
                         ("ABZ1", "ABZ2", "?", "ABZ3", "ABZ4"))
        for body in ("aa-[bb]", "aa bb#", "aa bb?", "aa ... bb", "aa [...] bb",
                     "aa {bb}", "aa [b]b"):
            self.assertEqual(clean_row("1. " + body, "ABZ1 ABZ2"), "markup_or_complex")
        self.assertEqual(clean_row("1. aa-bb", "ABZ1 ABZ2 ABZ3"), "alignment")
        self.assertEqual(clean_row("1. aa x", "ABZ1 ABZ2"), "alignment")
        self.assertEqual(clean_row("1. aa bb", "ABZ1 ABZ2+3"), ("ABZ1", "?"))
        self.assertEqual(list(windows([("a", "?", "b"), ("c",)], 2)), [])
        with self.assertRaises(ValueError):
            parse(dict(atf="1. aa\n2. bb", signs="ABZ1"), {})
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "bad.json"
            p.write_text("[]", encoding="utf-8")
            with self.assertRaises(ValueError):
                load(p)

    def test_transitive_block_and_id_boundary(self):
        records = [sample("K.1", notes=dict(text="see K.2, also BM.120")),
                   sample("K.2"), sample("K.3"), sample("K.4"), sample("BM.12")]
        records[2]["externalNumbers"] = records[3]["externalNumbers"] = {"cdliNumber": "x"}
        run = tuple("ABCDEFGHIJ")
        groups = components(records, [[], [run], [run], [], []])
        self.assertEqual(len(set(groups[:4])), 1)
        self.assertNotEqual(groups[0], groups[4])

    def test_fixed_median(self):
        self.assertEqual(query([tuple("ABCDEFGH")]), tuple("BCDEF"))
        self.assertIsNone(query([tuple("ABXAB")]))
        self.assertIsNone(query([tuple("ABC?DEF")]))

    def test_distinguish_source_loss_from_guaranteed_completion(self):
        pool = {0: [tuple("ABXDE")], 1: [tuple("ABYDE")],
                2: [tuple("DE"), tuple("AB")], 3: [tuple("ABXDE")]}
        groups = [{0, 3}, {1}, {2}, {0, 3}]
        results = evaluate(pool, groups, verify=True)
        self.assertEqual(results["drop_source"]["flanks_unique"], 0)
        self.assertEqual(results["drop_group"]["flanks_unique"], 2)
        self.assertEqual(results["drop_group"]["different"], 2)
        self.assertEqual(results["one_per_group"]["different"], 1)
        self.assertEqual(results["drop_group"]["pairs_unique"], 0)

    def test_inconsistent_middle_and_noncontiguous_hits(self):
        pool = {0: [tuple("ABXDE")], 1: [tuple("ABYDE"), tuple("ABZDE")],
                2: [tuple("DE"), tuple("AB")]}
        groups = [{i} for i in pool]
        self.assertEqual(evaluate(pool, groups)["drop_group"]["conflict"], 1)
        index = build_index(pool)
        bag, flanks = retrieve(index, ("A", "B"), ("D", "E"))
        expected = rank(["A B ? D E"], {i: [" ".join(row) for row in rows]
                                         for i, rows in pool.items()})
        self.assertEqual(bag, {r["id"] for r in expected})
        self.assertNotIn(2, flanks)
        self.assertEqual(flanks[1], {"Y", "Z"})
