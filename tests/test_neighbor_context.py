"""Invented neighborhoods for the BF-19 comparison."""
import unittest
from unittest.mock import patch

from neighbor_context import compare, decisions, describe, evaluate, lengths, search, verdict
from tablet_readings import features
from xi_split import Reading


def reading(row, text="A B C", copy=0, origin="P"):
    return Reading((row, 0, copy), (origin,), tuple(text.split()), False)


def pairs(text):
    return features(text.split())


class NeighborTests(unittest.TestCase):
    def test_context_can_be_missing_or_comparable_but_unmatched(self):
        a, b = pairs("A B C"), pairs("D E F")
        self.assertEqual(compare((None, a), (b, b)), (None, 0))
        self.assertEqual(verdict([(None, 0)]), "rejected")
        self.assertEqual(verdict([(None, None)]), "unknown")
        self.assertEqual(verdict([(1, 1), (None, 1)]), "rejected")
        self.assertEqual(verdict([(1, 1), (None, None)]), "unknown")
        self.assertEqual(verdict([(2, None), (None, None)]), "supported")

    def test_reverse_control_and_cutoff(self):
        a, b = pairs("A B C"), pairs("D E F")
        self.assertEqual(decisions((a, b), [(b, a)]),
                         dict(ordered="rejected", one_pair="rejected", reversed="supported"))
        self.assertEqual(decisions((a, b), [(None, pairs("D E X"))]),
                         dict(ordered="rejected", one_pair="supported", reversed="rejected"))

    def test_gaps_and_duplicate_pair_types(self):
        self.assertEqual(compare((pairs("A B ? C D"), pairs("A B ? A B")),
                                 (pairs("A B C"), pairs("A B ? A B"))), (1, 1))

    def test_withdrawal_hides_neighbor_without_compressing_a_hole(self):
        a, b, c = reading(1), reading(2, "P Q R"), reading(3, "D E F")
        links = {a.key: (None, b.key), b.key: (a.key, c.key), c.key: (b.key, None)}
        self.assertEqual(search(a.tokens, [a, b, c], links).windows, ((None, pairs("P Q R")),))
        self.assertEqual(search(a.tokens, [a, c], links).windows, ((None, None),))

    def test_one_pair_rivals_rule_out_a_copy_even_with_perfect_neighbors(self):
        a, b = reading(1), reading(1, "C D E", 1)
        refs = [a, b, reading(2, "C D X"), reading(3, "D E X"), reading(4, "P Q R")]
        links = {a.key: (None, None), b.key: (refs[-1].key, None)}
        hit = search("A B C D E".split(), refs, links)
        self.assertEqual(hit.top, (a, b))
        self.assertEqual(hit.qualified, (a,))
        self.assertEqual(hit.windows, ((None, None),))

    def test_restored_tie_requires_evidence_on_both_rows(self):
        a, b = reading(1), reading(2)
        x, y = reading(3, "P Q R"), reading(4, "X Y Z")
        pool = [a, b, x, y]
        for other, expected in ((y.key, "answer"), (None, "unresolved"), (x.key, "unresolved")):
            links = {a.key: (x.key, None), b.key: (other, None)}
            missing = search(a.tokens, [b, x, y], links)
            present = search(a.tokens, pool, links)
            self.assertFalse(present.qualified)
            case = describe((pairs("P Q R"), None), missing, present, 1, pool, links)
            self.assertEqual(case["tie"], expected)

    def test_same_provenance_never_supplies_a_counterpart(self):
        a, b = reading(1), reading(1, copy=1)
        links = {a.key: (None, None), b.key: (None, None)}
        self.assertEqual(evaluate([a, b], links, [], {})["queries"], 0)
        other = reading(1, copy=1, origin="Q")
        result = evaluate([a, other], links, [reading(0)], {(0, 0, 0): (None, None)})
        self.assertEqual(result["queries"], 2)
        self.assertEqual(result["counts"]["ordered"]["correct"]["unknown"], 2)
        self.assertEqual(result["counts"]["ordered"]["missing_work"]["unknown"], 2)

    def test_length_audit_distinguishes_short_from_unavailable(self):
        def record(n, items):
            number = dict(number=n, hasPrime=False, prefixModifier=None,
                          suffixModifier=None, type="LineNumber")
            return dict(manuscriptId=1, labels=["o"], paratext=[], omittedWords=[],
                        line=dict(content=[dict(type=t) for t in items], lineNumber=number))

        lines = [dict(variants=[dict(manuscripts=[record(i, t)])])
                 for i, t in enumerate(("AB", "ABC", "A?B"), 1)]
        with patch("neighbor_context.literal", side_effect=lambda item: [item["type"]]):
            self.assertEqual(lengths(dict(lines=lines), [(0, 0, 0), (1, 0, 0)]),
                             [[None, 2], [1, 0]])
