"""Synthetic BF-25 queues in baseline order."""
from itertools import permutations, product
import unittest

from batch_transfer import Batch
from equal_scores import ceiling, compare, defer_ties


def hit(key, row, score=3, work="A", confirmed=True):
    return dict(id=key, work=work, row=row, score=score, confirmed=confirmed)


class EqualScoreTests(unittest.TestCase):
    def test_stable_deferral_remembers_higher_scores_and_scopes_rows_by_work(self):
        ranked = [hit("a", 0, 4), hit("b", 0, 4),
                  hit("z", 0), hit("y", 0, work="B"), hit("x", 0), hit("w", "r"),
                  hit("v", 0, work="B"), hit("u", "s"),
                  hit("t", 0, confirmed=False), hit("p", 9, confirmed=False)]
        self.assertEqual([h["id"] for h in defer_ties(ranked)], list("abywuzxvtp"))
        self.assertEqual([h["id"] for h in defer_ties(ranked, reset=True)], list("abzywuxvtp"))

    def test_ceiling_matches_every_legal_tie_order_at_each_cutoff(self):
        # The wrong call b predicts a row that e later gets right.
        high = [hit("a", 0, 4), hit("b", 1, 4)]
        tied = [hit("c", 0), hit("d", 2), hit("e", 1), hit("f", 1), hit("g", 0, work="B")]
        fixed = [hit("h", 7, confirmed=False), hit("i", 8, confirmed=False)]
        ranked = high + tied + fixed
        correct = {h["id"]: (h["work"], h["row"]) for h in ranked if h["id"] not in {"b", "d", "h"}}
        orders = [list(a + b) + fixed for a, b in product(permutations(high), permutations(tied))]
        for budget in range(1, len(ranked) + 2):
            best = max(len({correct[h["id"]] for h in order[:budget] if h["id"] in correct})
                       for order in orders)
            self.assertEqual(ceiling(ranked, correct, budget), best, budget)

    def test_default_budget_can_reach_past_twenty_only_in_a_confirmed_tie(self):
        ranked = [hit(str(i), i, 4) for i in range(19)] + [hit("repeat", 0), hit("last", 19)]
        correct = {h["id"]: ("A", h["row"]) for h in ranked}
        self.assertEqual(ceiling(ranked, correct), 20)
        ranked[-1]["score"] = 2
        self.assertEqual(ceiling(ranked, correct), 19)
        self.assertEqual(ceiling(ranked, {}), 0)
        self.assertEqual(ceiling([], {}), 0)


class EvaluationTests(unittest.TestCase):
    def test_a_false_confirmation_can_win_a_tie(self):
        hits = [hit(f"{i:02x}", 0) for i in range(20)] + [hit("14", 1)]
        correct = {h["id"]: ("A", 0) for h in hits[:20]}
        result = compare(Batch(hits, correct))
        self.assertEqual(result["score"]["correct"], 20)
        self.assertEqual(result["tie"]["correct"], 19)
        self.assertEqual(result["tie"]["gained"], 0)
        self.assertEqual(result["ceiling"], 1)

    def test_a_lower_scoring_repeat_can_hide_a_correct_reading(self):
        # A wrong call already predicted row 0. A lower score gets it right.
        high = [hit(f"{i:02x}", i, 4) for i in range(19)]
        tied = [hit("13", 0), hit("14", 19)]
        result = compare(Batch(high + tied, {"13": ("A", 0), "14": ("A", 19)}))
        self.assertEqual(result["tie"], dict(correct=1, rows=1, gained=1, lost=1, shared=1))
        self.assertEqual(result["reset"]["lost"], 0)
        self.assertEqual(result["cuts"], 1)
