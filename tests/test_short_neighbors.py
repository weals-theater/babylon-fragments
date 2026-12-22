"""Synthetic BF-20 checks for the separation of centers and context."""
import unittest
from unittest.mock import patch

from neighbor_context import search, window
from short_neighbors import evaluate, prepare, support
from xi_split import collect


def record(witness, number, tokens, omitted=False):
    address = dict(type="LineNumber", number=number, hasPrime=False,
                   prefixModifier=None, suffixModifier=None)
    return dict(manuscriptId=witness, labels=["i"], paratext=[],
                omittedWords=[0] if omitted else [],
                line=dict(lineNumber=address, content=[dict(type=t) for t in tokens.split()]))


def edition(*rows):
    sources = [dict(id=i, type="Library", provenance=str(i)) for i in (1, 2)]
    lines = [dict(variants=[dict(manuscripts=records)]) for records in rows]
    return dict(manuscripts=sources, lines=lines)


@patch("xi_split.bf06.literal", new=lambda word: [word["type"]])
class ShortNeighborTests(unittest.TestCase):
    def test_short_records_never_enter_the_ranking_or_erase_exclusivity(self):
        panel = prepare(edition([record(1, 1, "A B C")], [record(1, 2, "A B")],
                                [record(1, 3, "B C")]))
        center, = panel.centers
        hit = search(center.tokens, panel.centers, panel.links)
        self.assertEqual(len(hit.exclusive), 2)
        self.assertEqual(hit.windows, ((None, None),))
        self.assertEqual(panel.short_counts(), dict(single_pair=2, beside_center=1))

    def test_omissions_spanning_and_isolated_signs_cannot_supply_context(self):
        for neighbor in (record(1, 2, "C D", omitted=True), record(1, 2, "A ? B"),
                         record(1, 2, "A B LineBreak")):
            panel = prepare(edition([record(1, 1, "A B C")], [neighbor]), control=True)
            self.assertEqual(panel.links[(0, 0, 0)], (None, None))

    def test_short_reference_on_removed_row_stays_hidden(self):
        panel = prepare(edition([record(1, 1, "A B"), record(2, 1, "A B")],
                                [record(1, 2, "X Y Z"), record(2, 2, "X Y Z")]))
        q, candidate = panel.centers
        query = window(q, panel.links, panel.context)
        kept = panel.outside(q.family)
        self.assertTrue(all(r.family != q.family for r in kept.values()))
        present = support(query, [candidate], panel.links, kept)
        removed = support(query, [candidate], panel.links, panel.outside(q.family, 0))
        self.assertEqual(present["decision"], "supported")
        self.assertEqual(removed["decision"], "unknown")

    def test_one_side_can_protect_a_wrong_match_even_if_the_other_side_fails(self):
        data = edition([record(1, 1, "P Q")], [record(2, 1, "P Q")],
                       [record(1, 2, "A B C"), record(2, 2, "A B C")],
                       [record(1, 3, "R S")], [record(2, 3, "R S")],
                       [record(2, 6, "P Q")], [record(2, 7, "A B C")],
                       [record(2, 8, "U V")])
        result = evaluate(prepare(data), prepare(edition(), control=True))
        self.assertEqual(result["queries"], 2)
        self.assertEqual(result["transitions"]["induced"], {"unknown_to_supported": 1})
        case, = result["cases"]
        self.assertEqual(case["missing"]["shared"], [(1, 0)])
        self.assertEqual(case["restored_answer"]["shared"], [(1, 1)])
        self.assertEqual(case["tie"], "unresolved")

    def test_zero_pairs_cannot_be_an_eligibility_threshold(self):
        with self.assertRaisesRegex(ValueError, "positive"):
            collect(edition(), minimum_pairs=0)
