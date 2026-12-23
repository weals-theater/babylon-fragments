"""Invented single-line searches for the review queue."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import match


def case(key="q", row=0, work="A", line="A B C", confirmed=True):
    item = dict(id=key, work=work, query=[line], candidates={"x": [line]},
                candidate_rows={"x": row})
    if confirmed:
        item.update(query_neighbors=["P Q", "R S"], candidate_neighbors={"x": ["P Q", "R S"]})
    return item


class BatchTests(unittest.TestCase):
    def test_abstain_on_ties_pooled_pairs_and_hidden_rivals(self):
        q = dict(id="q", work="A", query=["A B C"], candidates={"a": ["A B C"], "b": ["A B C"]})
        tied = dict(q, candidate_neighbors={"a": ["P Q", "R S"]}, query_neighbors=["P Q", "R S"])
        split = dict(q, candidates={"a": ["A B"], "b": ["B C"]}, candidate_rows={"a": 1, "b": 1})
        covered = dict(q, candidates={"a": ["A B C"], "b": ["A B"], "c": ["B C"]})
        for item in (tied, split, covered):
            self.assertEqual(match.rank_batch([item], review=False), [])
        self.assertEqual(match.rank_batch([case()], minimum=3), [])
        covered = dict(q, query=["A B C D"], candidates={"a": ["A B C D"], "b": ["A B C"], "c": ["C D"]})
        self.assertEqual(match.rank_batch([covered], minimum=3), [])

    def test_confirmation_cannot_mix_copies_or_reverse_or_bridge_neighbors(self):
        q = dict(case(), candidates={"a": ["A B C"], "b": ["A B C"]}, candidate_rows={"a": 0, "b": 0})
        for neighbors in ({"a": ["P Q", None], "b": [None, "R S"]},
                          {"a": ["R S", "P Q"]}, {"a": ["P ? Q", "R S"]}):
            hit, = match.rank_batch([dict(q, candidate_neighbors=neighbors)])
            self.assertFalse(hit["confirmed"])
            self.assertEqual([r["id"] for r in hit["readings"]], ["a", "b"])

    def test_only_an_exclusive_top_copy_can_confirm(self):
        # D E and E F both occur on rival rows. The short copy is below the top.
        q = dict(case(line="A B C D E F"), candidates={"a": ["A B C"], "b": ["D E F"],
                 "c": ["C D"], "d": ["D E"], "e": ["E F"]},
                 candidate_rows={"a": 0, "b": 0, "c": 0, "d": 1, "e": 2})
        for key in ("a", "b", "c"):
            hit, = match.rank_batch([dict(q, candidate_neighbors={key: ["P Q", "R S"]})])
            self.assertEqual(hit["confirmed"], key == "a")
            self.assertEqual((hit["row"], hit["score"]), (0, 2))

    def test_default_rows_and_review_switch_keep_rank_evidence(self):
        q = dict(id="q", work="A", query=["A B C D E F"], candidates={"x": ["A B C X Y Z"]})
        for review in (True, False):
            hit, = match.rank_batch([q], review=review)
            self.assertEqual((hit["row"], hit["confirmed"]), ("x", False))
            self.assertEqual(hit["readings"], match.rank(q["query"], q["candidates"], review=review))
            self.assertEqual("review" in hit["readings"][0], review)

    def test_work_scoped_diversity_then_global_limit_and_unconfirmed_suffix(self):
        queries = [case("a", 0, "B"), case("c", 0), case("a", 0, "A"), case("b", 0),
                   case("d", 1), case("z", 0, line="A B C D"),
                   case("v", 2, confirmed=False), case("u", 0, line="A B C D E", confirmed=False)]
        hits = match.rank_batch(iter(queries))
        self.assertEqual([(h["id"], h["work"]) for h in hits],
                         [("z", "A"), ("a", "B"), ("d", "A"), ("a", "A"),
                          ("b", "A"), ("c", "A"), ("u", "A"), ("v", "A")])
        self.assertEqual(match.rank_batch(queries, limit=3), hits[:3])
        self.assertEqual([h["work"] for h in match.rank_batch(queries, diversity=False, limit=2)],
                         ["A", "A"])
        self.assertEqual(len(match.rank_batch(case(str(i)) for i in range(25))), 25)

    def test_duplicate_even_on_abstention_and_invalid_options(self):
        empty = dict(case(confirmed=False), candidates={}, candidate_rows={})
        with self.assertRaises(ValueError):
            match.rank_batch([empty, case()])
        for opts in ({"minimum": 1}, {"limit": 0}, {"limit": -1}):
            with self.assertRaises(ValueError):
                match.rank_batch([case()], **opts)
        for fields in ({"query_neighbors": ["P Q"]}, {"query_neighbors": ["P Q", 0]},
                       {"candidate_neighbors": {"x": "P Q"}}, {"candidate_neighbors": {"y": [None, None]}}):
            with self.assertRaises(ValueError):
                match.rank_batch([dict(case(), **fields)])

    def test_cli_switches_apply_to_batch(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "cases.json"
            path.write_text(json.dumps({"queries": [case("a"), case("b"), case("c", 1)]}), encoding="utf-8")
            cmd = [sys.executable, match.__file__, str(path), "--no-diversity", "--limit", "2"]
            self.assertEqual([h["id"] for h in json.loads(subprocess.check_output(cmd))], ["a", "b"])

    def test_never_join_lines_inside_a_string(self):
        for boundary in ("\n", "\r", "\u2028", "\u2029", "\x85", "\v", "\f"):
            for fields in ({"query": ["A B" + boundary + "C"]},
                           {"candidates": {"x": ["A B" + boundary + "C"]}},
                           {"query_neighbors": ["P" + boundary + "Q", "R S"]},
                           {"candidate_neighbors": {"x": ["P Q", "R" + boundary + "S"]}}):
                with self.assertRaises(ValueError):
                    match.rank_batch([dict(case(), **fields)])

    def test_malformed_batch_or_passage(self):
        for queries in (None, {}, "", [dict(case(), query=["A B", "C D"])],
                        [dict(case(), work="")], [dict(case(), candidate_rows={"x": True})]):
            with self.assertRaises(ValueError):
                match.rank_batch(queries)
