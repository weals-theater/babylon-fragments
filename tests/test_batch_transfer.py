"""Invented controls for the BF-24 production comparison."""
from unittest import TestCase

from batch_transfer import Batch, cases, combine, compare, tie_ranges, verify
from short_neighbors import Panel
from top_twenty import Queue, Suggestion, assignment
from xi_split import Reading


class TransferTests(TestCase):
    def test_withdrawn_row_cannot_confirm_another_location(self):
        # The withheld row also supplies the previous line of a different center.
        q = Reading((1, 0, 0), ("a",), ("A", "B", "C"), False)
        r = Reading((1, 0, 1), ("b",), q.tokens, False)
        s = Reading((2, 0, 0), ("b",), q.tokens, False)
        t = Reading((3, 0, 0), ("b",), ("D", "E"), False)
        panel = Panel([q, r, s], {x.key: x for x in (q, r, s, t)},
                      {q.key: (None, None), r.key: (None, s.key), s.key: (r.key, t.key)})
        ids = [assignment(i) for i in range(3)]
        missing = next(cases("x", panel, panel, ids, "missing_row"))
        self.assertEqual(missing["candidate_rows"], {"0": 2})
        self.assertEqual(missing["candidate_neighbors"], {"0": [None, "D E"]})
        foreign = next(cases("x", panel, panel, ids, "missing_work"))
        self.assertEqual(foreign["candidate_neighbors"]["2"], ["A B C", "D E"])

    def test_confirmed_error_can_replace_a_correct_repeat(self):
        # The first 20 calls are correct. Number 21 offers a new but wrong location.
        hits = [dict(id=f"{i:02x}", work="A", score=30 - i, confirmed=True, row=i // 2)
                for i in range(21)]
        labels = {h["id"]: ("A", h["row"]) for h in hits[:20]}
        batch = Batch(hits, labels)
        result = compare(batch)
        self.assertEqual((result["baseline_correct"], result["correct"]), (20, 19))
        self.assertEqual((result["gained"], result["lost"]), (0, 0))
        self.assertEqual(tie_ranges([batch])["declines"], 100)

    def test_separate_work_rows_and_repeated_keys(self):
        def one(key, work):
            hit = dict(id=key, work=work, score=2, confirmed=False, row=1)
            return Batch([hit], {key: (work, 1)})

        a, b = one("01", "A"), one("02", "B")
        self.assertEqual(compare(combine([a, b]))["rows"], 2)
        with self.assertRaises(ValueError):
            compare(combine([a, a]))

    def test_parity_check_detects_a_changed_location_beyond_the_budget(self):
        hits = [dict(id=f"{i:02x}", work="A", score=2, confirmed=False, row=i)
                for i in range(21)]
        expected = Queue([Suggestion(bytes([i]), 2, False, ("A", i)) for i in range(21)], {}, set())
        verify(hits, expected)
        hits[-1]["row"] = 0
        with self.assertRaises(ValueError):
            verify(hits, expected)
