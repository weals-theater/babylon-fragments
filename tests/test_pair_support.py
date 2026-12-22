"""Invented readings only. The four signs in a run can all be misleading."""
from itertools import combinations, product
import unittest

import pair_support as study
import gilgamesh_lines as bf06


def choose(query, *pool):
    return study.choose(query.split(), [(r, s.split()) for r, s in pool])


class PairSupportTests(unittest.TestCase):
    def test_overlap_in_either_reading_is_enough_to_veto(self):
        for a, b in (("A B C", "A B ? B C"), ("A B ? B C", "A B C"),
                     ("A B A B", "A B A B")):
            self.assertEqual(choose(a, (1, b)), study.Decision(1, 2, False))

    def test_late_occurrence_and_reverse_order_can_qualify(self):
        got = choose("A B C ? A B", (1, "B C ? A B"))
        self.assertEqual(got, study.Decision(1, 2, True))

    def test_a_gap_cannot_supply_an_adjacent_pair(self):
        self.assertEqual(choose("A B C D", (2, "A ? B C ? D")), study.Decision())
        self.assertEqual(choose("A B ? C D", (2, "A B C D")),
                         study.Decision(2, 2, True, False))

    def test_four_slots_with_gaps_against_explicit_disjoint_spans(self):
        def spans(tokens):
            items = [(i, tokens[i:i + 2]) for i in range(len(tokens) - 1)
                     if "?" not in tokens[i:i + 2]]
            return {frozenset((p, q)) for (i, p), (j, q) in combinations(items, 2)
                    if j > i + 1 and p != q}

        cases = {s: spans(s) for s in product("AB?", repeat=4)}
        for a, valid_a in cases.items():
            for b, valid_b in cases.items():
                self.assertEqual(study.disjoint(a, b), bool(valid_a & valid_b), (a, b))


class WinnerTests(unittest.TestCase):
    def test_no_lower_reading_or_runner_up_can_rescue_incompatible_types(self):
        # AB and CA are disjoint only in the query, BC and AB only in the winner.
        got = choose("A B C A", (1, "B C A B"), (1, "A B ? C A"), (2, "A B ? C A"))
        self.assertEqual(got, study.Decision(1, 3, False))

    def test_top_readings_at_one_row_can_qualify_but_cannot_pool(self):
        self.assertEqual(choose("A B C D", (3, "A B C"), (3, "B C D")),
                         study.Decision(3, 2, False))
        self.assertEqual(choose("A B C D", (3, "A B C"), (3, "A B ? C D")),
                         study.Decision(3, 2, True))

    def test_distinct_row_tie_survives_even_if_only_one_passes(self):
        self.assertEqual(choose("A B C D", (3, "A B C"), (4, "A B ? C D")),
                         study.Decision(None, 2, False))
        self.assertEqual(choose("A B C D"), study.Decision())

    def test_one_common_run_can_survive_when_the_answer_is_missing(self):
        # The unrelated row differs only outside the shared four-sign run.
        line = tuple("Q A B C D".split())
        decoy = tuple("X A B C D".split())
        records = [("a", 0, line), ("b", 0, line), ("c", 1, decoy)]
        counts = study.evaluate(records, [("d", 0, decoy)])
        self.assertEqual(counts["queries"], 2)
        self.assertEqual(counts["present"]["correct_kept"], 2)
        for key in ("missing_row", "missing_work"):
            self.assertEqual(counts[key]["wrong_kept"], 2)
            self.assertEqual(counts[key]["wrong_shared_run"], 2)
            self.assertEqual(counts[key]["correct"], 0)

    def test_whole_family_withheld_even_when_readings_are_identical(self):
        line = tuple("A B C D".split())
        self.assertEqual(study.evaluate([("a", 0, line), ("a", 0, line)], [])["queries"], 0)


class AssemblyTests(unittest.TestCase):
    def test_changed_missing_row_count_aborts_the_check(self):
        with self.assertRaisesRegex(ValueError, "baseline"):
            study.check_xii(dict(queries=86, present=dict(correct=17, wrong=17),
                                 missing_row=dict(wrong=36)))

    def test_repeated_museum_stem_aborts_even_with_different_suffixes(self):
        def edition(suffix):
            m = dict(type="Library", museumNumber=dict(prefix="X", number="1", suffix=suffix))
            return dict(manuscripts=[m])
        with self.assertRaises(ValueError):
            study.check_split([edition("a"), edition("b")])

    def test_omitted_reading_excluded_only_when_requested(self):
        witness = dict(id=7, type="Library", provenance="X", period="Y",
                       siglumDisambiguator="1")
        variant = dict(manuscripts=[dict(manuscriptId=7, omittedWords=[1])])
        edition = dict(manuscripts=[witness], lines=[dict(variants=[variant])])
        with self.assertRaises(ValueError):
            bf06.prepare(edition)
        readings, audit = bf06.prepare(edition, keep_tokens=True, skip_omitted=True)
        self.assertEqual(readings, [])
        self.assertEqual(audit["excluded_omissions"], 1)
