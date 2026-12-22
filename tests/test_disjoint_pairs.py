"""Invented examples only. No external files or language data."""
import unittest
from pathlib import Path

from disjoint_pairs import (Reading, decisions, disjoint_options, evaluate,
                            prepare, read_snapshot)
from match import rank


def compare(query, candidates):
    pool = [Reading("B", row, text) for row, text in candidates]
    hits = rank([query], {i: [r.text] for i, r in enumerate(pool)})
    return decisions(Reading("A", 0, query), pool, hits)[0]


class DisjointTests(unittest.TestCase):
    def test_absent_work_short_formula_can_supply_both_points(self):
        # Only unrelated works are indexed. The first shares just one short run.
        query = "L ? A B C ? R"
        other = "M ? A B C ? S"
        hit, = rank([query], {"ref": [other]})
        self.assertEqual(hit["score"], 2)
        self.assertEqual([e["pair"] for e in hit["evidence"]],
                         [["A", "B"], ["B", "C"]])
        self.assertEqual(compare(query, [(1, other), (2, "A ? B C")]),
                         ("wrong", "veto", "below"))

    def test_longer_formula_still_misleads_and_short_true_hit_is_lost(self):
        self.assertEqual(compare("L ? A B C D", [(1, "M ? A B C D")]),
                         ("wrong", "wrong", "wrong"))
        self.assertEqual(compare("A B C", [(0, "A B C")]),
                         ("correct", "veto", "below"))

    def test_same_pair_types_must_be_disjoint_on_both_sides(self):
        self.assertFalse(disjoint_options("A B ? A B"))
        self.assertFalse(disjoint_options("A ? B C D"))
        for left, right in [("A B C", "A B ? B C"), ("A B ? B C", "A B C")]:
            self.assertEqual(compare(left, [(0, right)])[1], "veto")
        # A later occurrence can work even when the first overlaps.
        self.assertEqual(compare("A B C ? A B", [(0, "B C ? A B")]),
                         ("correct", "correct", "below"))

    def test_tie_between_rows_stays_tied_but_same_row_can_use_either_reading(self):
        query = "A B C ? A B"
        self.assertEqual(compare(query, [(1, "A B C"), (0, "A B ? B C")]),
                         ("tie", "tie", "below"))
        self.assertEqual(compare(query, [(0, "A B C"), (0, "A B ? B C")]),
                         ("correct", "correct", "below"))

    def test_incompatible_disjoint_choices_do_not_promote_a_runner_up(self):
        # AB + CA in the query, BC + AB in the winner. All three types match.
        self.assertEqual(compare("A B C A", [(1, "B C A B"), (0, "A B ? C A")]),
                         ("wrong", "veto", "wrong"))

    def test_exclude_whole_group_and_all_copies_of_target_row(self):
        data = [Reading("A", 0, "A B C D"), Reading("A", 1, "A B C D"),
                Reading("B", 0, "A B C D"), Reading("B", 0, "A B C D"),
                Reading("B", 2, "A B C")]
        result = evaluate(data)
        self.assertEqual(result["groups"]["A"]["queries"], 1)
        self.assertEqual(result["groups"]["A"]["present_correct"], 1)
        self.assertEqual(result["groups"]["A"]["absent_lost_wrong"], 1)
        self.assertEqual(result["counts"]["absent_baseline"], {"wrong": 3})
        example = result["first_wrong_veto"]
        self.assertEqual(example["arm"], "absent")
        self.assertEqual(example["outside_rows_with_triplet"], 1)
        self.assertEqual(example["query"]["shared_starts"], [1, 2])


def item(kind, value, **fields):
    return dict(type=kind, value=value, cleanValue=value, enclosureType=[],
                erasure="NONE", **fields)


def word(value):
    sign = item("Reading", value, flags=[], modifiers=[],
                nameParts=[item("ValueToken", value)])
    return item("Word", value, normalized=False, language="AKKADIAN",
                hasVariantAlignment=False, hasOmittedAlignment=False, parts=[sign])


class ScreeningTests(unittest.TestCase):
    def test_reject_unpinned_bytes_before_parsing(self):
        with self.assertRaisesRegex(ValueError, "pinned"):
            read_snapshot(Path(__file__))

    def test_damage_and_metadata_cannot_add_pairs_or_join_rows(self):
        restored, flagged, nested = word("C"), word("F"), word("G")
        restored["enclosureType"] = ["BROKEN_AWAY"]
        flagged["parts"][0]["flags"] = ["?"]
        nested["parts"][0]["nameParts"][0]["enclosureType"] = ["BROKEN_AWAY"]

        def record(*tokens, omitted=None):
            return dict(manuscriptId=1, line=dict(content=tokens),
                        omittedWords=omitted or [], labels=["A B C D"])

        intact = [word(x) for x in "ABCD"]
        records = [record(word("A"), word("B"), restored, word("D"), word("E"),
                          flagged, nested, word("H")),
                   record(*intact, omitted=[2]), record(*intact, {"type": "LineBreak"}),
                   record(word("A"), word("B")), record(word("C"), word("D"))]
        data = dict(manuscripts=[dict(id=1, museumNumber={"number": "A B C"},
                                     provenance="X", type="Library")],
                    lines=[dict(variants=[dict(manuscripts=records, text="A B C D")])])
        readings, audit = prepare(data)
        self.assertEqual(readings, [Reading("X", 0, "A B ? D E ? ? H")])
        self.assertEqual(audit["too_few_pairs"], 2)
        self.assertEqual(audit["omissions"], 1)
        self.assertEqual(audit["spanning"], 1)
