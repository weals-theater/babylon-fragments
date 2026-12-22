import unittest
from collections import Counter

from fallback_study import SETTINGS, challenge, generate, hybrid_score, needs_fallback
from match import pairs


class FallbackTests(unittest.TestCase):
    def test_no_retry_when_adjacent_visible_lines_fail(self):
        adjacent = ["A B C", "D E F"]
        self.assertFalse(needs_fallback(adjacent))
        self.assertEqual(hybrid_score(False, 0, 4, 6), 0)
        self.assertEqual(hybrid_score(False, 2, 4, 6), 2)
        for missing in ("", "A ? B", "C"):
            self.assertTrue(needs_fallback([adjacent[0], missing, adjacent[1]]))
        self.assertTrue(needs_fallback(["A B C D ? E"]))
        self.assertEqual(hybrid_score(True, 0, 2, 6), 0)
        self.assertEqual(hybrid_score(True, 0, 3, 6), 3)

    def test_hard_controls_share_three_pairs_and_differ_from_positives(self):
        for kind in ("single", "formula"):
            ref, pos, hard = challenge("T", kind, "A B C", True)
            _, _, ordinary = challenge("T", kind, "A B C", False)
            self.assertNotEqual(pos, hard)
            self.assertEqual(len(pairs(ref).keys() & pairs(ordinary).keys()), 2)
            self.assertEqual(len(pairs(ref).keys() & pairs(hard).keys()), 3)
            self.assertEqual(needs_fallback(hard), kind == "single")

    def test_only_designated_absent_cases_change(self):
        refs, base = generate(3102, 0, 0)
        dev_refs, dev = generate(3101, 1, 1)
        self.assertFalse(base.keys() & dev.keys())
        self.assertFalse({p for lines in refs.values() for p in pairs(lines)} &
                         {p for lines in dev_refs.values() for p in pairs(lines)})
        for singles, formulas in SETTINGS:
            current, cases = generate(3102, singles, formulas)
            self.assertEqual(current, refs)
            self.assertEqual(cases.keys(), base.keys())
            changed = [q for key, q in cases.items() if q != base[key]]
            self.assertFalse(any(q.target for q in changed))
            counts = Counter(q.condition for q in changed)
            self.assertEqual(counts["single"], singles * 8)
            self.assertEqual(counts["formula"], formulas * 8)
            self.assertEqual(len(changed), 8 * (singles + formulas))
            queries = list(cases.values())
            for pos, neg in zip(queries[::2], queries[1::2]):
                self.assertEqual([len(s.split()) for s in pos.lines],
                                 [len(s.split()) for s in neg.lines])
                self.assertEqual(needs_fallback(pos.lines), needs_fallback(neg.lines))
