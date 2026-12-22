"""Invented examples of review flags and diagnostic safeguards."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import match
from match_review import profile
from review_diagnostics import evaluate, run_length, search, variants
from xi_split import Reading

QUERY = ["A B C D E F"]
WEAK = ["A B C X Y Z"]


class ReviewTests(unittest.TestCase):
    def test_annotation_preserves_ranking_and_line_evidence(self):
        pool = {"best": WEAK, "other": ["D E X"]}
        for minimum in (1, 2, 3):
            with self.subTest(minimum=minimum):
                marked = match.rank(QUERY, pool, minimum)
                original = match.rank(QUERY, pool, minimum, review=False)
                if minimum <= 2:
                    review = marked[0].pop("review")
                    self.assertEqual(review["flag"], "weak_pair_overlap")
                    self.assertEqual(review["query_pairs"], 5)
                    self.assertEqual(review["min_qualifying_candidate_pairs"], 5)
                self.assertEqual(marked, original)

    def test_hidden_rivals_can_remove_the_last_exclusive_pair(self):
        hit, = match.rank(QUERY, {"best": WEAK, "x": ["A B"], "y": ["B C"]})
        self.assertNotIn("review", hit)

    def test_below_cutoff_ids_do_not_participate_in_sorting(self):
        hit, = match.rank(QUERY, {1: WEAK, "other": ["C D"], 2: ["D E"]})
        self.assertIn("review", hit)

    def test_row_tie_abstains_but_copies_of_one_row_share_the_flag(self):
        pool = {"a": WEAK, "b": WEAK, "c": ["D E"]}
        self.assertFalse(any("review" in h for h in match.rank(QUERY, pool)))
        rows = {"a": 0, "b": 0, "c": 1}
        hits = match.rank(QUERY, pool, 1, candidate_rows=rows)
        self.assertEqual([h["id"] for h in hits if "review" in h], ["a", "b"])

    def test_only_eligible_top_readings_can_protect_the_row(self):
        pool = {"a": WEAK, "b": ["D E F"], "c": ["D E"], "d": ["E F"]}
        rows = {"a": 0, "b": 0, "c": 1, "d": 2}
        hits = match.rank(QUERY, pool, candidate_rows=rows)
        self.assertTrue(all("review" in h for h in hits))
        pool["d"] = ["Y Z"]
        self.assertFalse(any("review" in h for h in match.rank(QUERY, pool, candidate_rows=rows)))

    def test_exact_half_higher_score_and_separate_pairs_are_protected(self):
        for candidate in (["A B C X Y"], ["A B C D X Y Z P"], ["A B X ? D E Y Z"]):
            hit, = match.rank(QUERY, {0: candidate})
            self.assertNotIn("review", hit)
        hit, = match.rank(["A B C D E"], {0: WEAK})
        self.assertNotIn("review", hit)

    def test_repeated_signs_across_lines_can_supply_separate_support(self):
        hit, = match.rank(QUERY + ["A B"], {0: WEAK + ["A B"]})
        self.assertNotIn("review", hit)
        hit, = match.rank(QUERY + ["A B"], {0: WEAK})
        self.assertIn("review", hit)

    def test_gaps_and_line_breaks_never_create_pairs(self):
        self.assertEqual(match.rank(QUERY, {0: ["A B ? C X Y Z"], 1: ["A B", "C X Y Z"]}), [])
        self.assertEqual(run_length("A B ? C D".split(), "A B ? C D".split()), 2)

    def test_require_a_complete_row_mapping(self):
        for rows in ({}, {"a": 1, "b": 1}, {"a": []}, {"a": True}):
            with self.assertRaisesRegex(ValueError, "candidate_rows"):
                match.rank(QUERY, {"a": WEAK}, candidate_rows=rows)

    def test_cli_example_and_compatibility_switch(self):
        root = Path(__file__).resolve().parents[1]
        cmd = [sys.executable, str(root / "match.py"), str(root / "review-example.json")]
        flagged, = json.loads(subprocess.check_output(cmd))
        legacy, = json.loads(subprocess.check_output(cmd + ["--no-review"]))
        self.assertEqual(flagged.pop("review")["flag"], "weak_pair_overlap")
        self.assertEqual(flagged, legacy)

    def test_cli_groups_copies_from_json(self):
        case = dict(query=QUERY, candidates={"a": WEAK, "b": WEAK},
                    candidate_rows={"a": 0, "b": 0})
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "example.json"
            path.write_text(json.dumps(case), encoding="utf-8")
            script = Path(__file__).resolve().parents[1] / "match.py"
            hits = json.loads(subprocess.check_output([sys.executable, str(script), str(path)]))
        self.assertEqual([h["id"] for h in hits if "review" in h], ["a", "b"])


class DiagnosticTests(unittest.TestCase):
    def test_restored_rival_breaks_exclusivity_without_changing_the_missing_search(self):
        def reading(row, origin, text):
            return Reading((row, 0, 0), (origin,), tuple(text.split()), False)

        pool = [reading(0, "P", "A B C"), reading(1, "Q", "A B C X Y"),
                reading(2, "Q", "A B X")]
        induced = evaluate(pool + [reading(0, "Q", "A B C")], [])
        stable = evaluate(pool + [reading(0, "Q", "P Q R")], [])
        for result in (induced, stable):
            self.assertEqual(result["counts"]["retained"]["missing"], 1)
        self.assertEqual(induced["counts"]["retained"]["induced"], 1)
        self.assertEqual(induced["cases"][0]["restored_top_rows"], 2)
        self.assertEqual(stable["cases"], [])

    def test_full_query_coverage_protects_two_pairs(self):
        pool = [(0, "A B C X Y".split()), (1, "A B X".split())]
        check, _ = search("A B C".split(), pool)
        self.assertEqual(variants(check), {"retained", "no_coverage", "overlap_only"})

    def test_middle_exclusive_pair_cannot_use_disjoint_outer_pairs(self):
        pool = [(0, "A B C D".split()), (1, "A B X".split()), (2, "Y C D".split())]
        check, _ = search("A B C D".split(), pool)
        self.assertEqual(check.supports[0].exclusive, {("B", "C")})
        self.assertTrue(check.overlapping)
        self.assertEqual(variants(check), {"retained", "overlap_only"})

    def test_abstentions_have_no_diagnostic_flags(self):
        self.assertEqual(variants(profile(QUERY, {}, [])), set())
        check, _ = search("A B C".split(), [(0, "A B C".split()), (1, "A B C".split())])
        self.assertEqual(variants(check), set())
