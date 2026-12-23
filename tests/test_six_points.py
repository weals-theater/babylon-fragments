"""BF-31 on invented queues. Exhaust the legal adjacent swaps."""
import unittest

from batch_transfer import Batch
from six_points import bounds, compare, defer, exchanges, orders, sensitivity


def hit(key, row, score=8, work="A", confirmed=True):
    return dict(id=key, row=row, score=score, work=work, confirmed=confirmed)


def legal_orders(ranked):
    """Freeze first occurrences before exploring any moves."""
    rows = [(h["work"], h["row"]) for h in ranked]
    first = {rows.index(row) for row in rows}
    pending = [tuple(range(len(ranked)))]
    seen = set()
    while pending:
        order = pending.pop()
        if order in seen:
            continue
        seen.add(order)
        yield tuple(ranked[i]["id"] for i in order)
        for k, (a, b) in enumerate(zip(order, order[1:])):
            left, right = ranked[a], ranked[b]
            if (a not in first and b in first and left["confirmed"] and right["confirmed"]
                    and left["score"] - right["score"] <= 6):
                pending.append(order[:k] + (b, a) + order[k + 2:])


class SixPointTests(unittest.TestCase):
    def setUp(self):
        self.ranked = [hit("a", 0, 9), hit("b", 0, 9), hit("c", 0),
                       hit("d", 0, work="B"), hit("e", 0, work="B"), hit("f", "x", 7),
                       hit("g", 2, 6), hit("h", "x", 6), hit("i", 3, 5),
                       hit("j", 4, 4), hit("k", 5, 3), hit("l", 6, 2),
                       hit("m", 0, confirmed=False), hit("n", 7, confirmed=False)]

    def test_firsts_cross_six_points_but_cannot_chain_across_seven_or_move_suffix(self):
        expected = dict(score="abcdefghijklmn", tie="abdcefghijklmn", one="adbfcegihjklmn",
                        two="adfbgceijhklmn", three="adfgbicejkhlmn",
                        four="adfgibjceklhmn", five="adfgijbkcelhmn",
                        six="adfgijkblcehmn", default="adfgijklbcehmn")
        queues = orders(self.ranked[::-1])
        for rule, keys in expected.items():
            self.assertEqual("".join(h["id"] for h in queues[rule]), keys, rule)
        self.assertEqual(defer(self.ranked), queues["six"])

    def test_bounds_count_distinct_memberships_at_every_cutoff(self):
        legal = list(legal_orders(self.ranked))
        for budget in range(len(self.ranked) + 2):
            choices = {frozenset(order[:budget]) for order in legal}
            for wrong in ("", "adg", "bfhi", "abcdefghijklmn"):
                correct = {h["id"]: (h["work"], h["row"]) for h in self.ranked if h["id"] not in wrong}
                floor = len(correct.keys() & set(legal[0][:budget]))
                safe = [s for s in choices if len(s & correct.keys()) >= floor]
                best = max(len({correct[k] for k in s if k in correct}) for s in safe)
                expected = dict(ceiling=best, selections=len(choices), unsafe=len(choices) - len(safe))
                self.assertEqual(bounds(self.ranked, correct, budget), expected, (budget, wrong))

    def test_later_exchange_can_restore_precision_after_wrong_entrant(self):
        ranked = [hit(f"{i:02d}", i) for i in range(18)]
        ranked += [hit("a", 0), hit("b", 1), hit("c", 18, 2), hit("d", 19, 2)]
        correct = {h["id"]: ("A", h["row"]) for h in ranked if h["id"] != "c"}
        self.assertEqual(bounds(ranked, correct), dict(ceiling=18, selections=3, unsafe=2))
        del correct["a"]
        self.assertEqual(bounds(ranked, correct), dict(ceiling=19, selections=3, unsafe=1))
        self.assertEqual(bounds([], {}), dict(ceiling=0, selections=1, unsafe=0))

    def test_duplicate_study_ids_and_invalid_limits(self):
        with self.assertRaises(ValueError):
            orders([hit("a", 0), hit("a", 1, work="B")])
        with self.assertRaises(ValueError):
            bounds(self.ranked, {}, -1)
        with self.assertRaises(ValueError):
            defer(self.ranked, -1)


class ReviewTests(unittest.TestCase):
    def test_default_membership_is_distinct_from_row_count_and_order(self):
        hits = [hit(f"{i:02x}", i, 10) for i in range(19)]
        correct = {h["id"]: ("A", h["row"]) for h in hits}
        # Both contenders for the last slot are wrong. Only Default
        # moves a two-point first ahead of a nine-point repeat.
        hits += [hit("13", 0, 9), hit("14", 19, 2)]
        batch = Batch(hits, correct)
        result = compare(batch)
        self.assertEqual(result["six"], result["default"])
        self.assertEqual(result["vs_default"]["swaps"], 1)
        self.assertEqual(sensitivity({"A": batch})["pooled"]["vs_default"]["identical"], 0)

        # With one fewer query both orders include every ID.
        shorter = Batch(hits[:18] + hits[19:], {k: v for k, v in correct.items() if k != "12"})
        ranked = orders(shorter.hits)
        self.assertNotEqual(ranked["six"], ranked["default"])
        self.assertEqual(sensitivity({"A": shorter})["pooled"]["vs_default"]["identical"], 100)

    def test_paired_losses_keep_the_same_order_across_works(self):
        def example(work, *wrong_scores):
            hits = [hit(f"{i:02x}", i // 2, 8, work) for i in range(20)]
            correct = {h["id"]: (work, h["row"]) for h in hits}
            for i, score in enumerate(wrong_scores):
                hits.append(hit(f"{20 + i:02x}", 10 + i, score, work))
            return Batch(hits, correct)

        # At five points a wrong first replaces a correct repeat. At six
        # the next first replaces a wrong repeat, restoring the correct count.
        hits = [hit(f"{i:02x}", i, 10, "C") for i in range(18)]
        hits += [hit("12", 0, 9, "C"), hit("13", 1, 8, "C"),
                 hit("14", 18, 4, "C"), hit("15", 19, 3, "C")]
        correct = {h["id"]: ("C", h["row"]) for h in hits if h["id"] not in {"12", "14"}}
        result = sensitivity({"A": example("A", 3), "B": example("B", 2),
                              "C": Batch(hits, correct), "D": example("D", 3, 2)})
        self.assertEqual(result["works"]["A"]["joint"], {"-1,-1": 100})
        self.assertEqual(result["works"]["B"]["joint"], {"0,-1": 100})
        self.assertEqual(result["works"]["C"]["joint"], {"-1,0": 100})
        self.assertEqual(result["works"]["D"]["joint"], {"-1,-2": 100})
        self.assertEqual(result["pooled"]["joint"], {"-3,-4": 100})
        self.assertEqual(result["pooled"]["vs_five"]["paired_counts"], {"1,-1": 100})
        self.assertEqual(result["incoming_errors"], {"B": {"present_2": 100}, "D": {"present_2": 100}})

    def test_correct_displacements_and_net_losses_differ(self):
        hits = [hit(f"{i:02x}", i // 2, 8) for i in range(20)]
        hits += [hit("14", 10, 2), hit("15", 11, 2)]
        correct = {h["id"]: ("A", h["row"]) for h in hits[:-1]}
        result = compare(Batch(hits, correct, frozenset(["15"])))
        self.assertEqual(result["five"]["correct"], 20)
        self.assertEqual(result["six"]["correct"], 19)
        self.assertEqual(result["vs_five"], dict(swaps=2, displaced=2, replacements=1,
                                                   net_loss=1, gained=1, lost=0))
        self.assertEqual(result["errors"], {"withdrawn_2": 1})
        self.assertEqual(result["correct_exit_scores"], {8: 2})
        self.assertEqual(result["counts"]["ceiling"], 11)

    def test_two_wrong_entrants_are_counted_separately(self):
        hits = [hit(f"{i:02x}", i // 2, 9) for i in range(20)]
        hits += [hit("14", 10, 3), hit("15", 11, 3)]
        correct = {h["id"]: ("A", h["row"]) for h in hits[:20]}
        report = compare(Batch(hits, correct, frozenset(["14"])), seed=0)
        self.assertEqual(report["errors"], {"withdrawn_3": 1, "present_3": 1})
        self.assertEqual(report["correct_exit_scores"], {9: 2})
        self.assertEqual(report["vs_score"]["net_loss"], 2)
        self.assertEqual(report["six"]["correct"], 18)

    def test_a_loss_already_present_at_five_points_is_not_new(self):
        hits = [hit(f"{i:02x}", i // 2, 8) for i in range(20)]
        hits += [hit("14", 10, 3), hit("15", 11, 2)]
        correct = {h["id"]: ("A", h["row"]) for h in hits if h["id"] != "14"}
        result = compare(Batch(hits, correct, frozenset()))
        self.assertEqual(result["vs_score"]["net_loss"], 1)
        self.assertEqual(result["vs_five"]["net_loss"], 0)
        self.assertEqual(result["errors"], {})
        self.assertEqual(result["correct_exit_scores"], {})

    def test_wrong_for_wrong_is_neutral_and_a_correct_replacement_has_negative_loss(self):
        a, b, c = hit("a", 1), hit("b", 1), hit("c", 2, 2)
        correct = {"a": ("A", 1)}
        self.assertEqual(exchanges([a, b], [a, c], correct),
                         dict(swaps=1, displaced=0, replacements=0, net_loss=0, gained=0, lost=0))
        correct["c"] = ("A", 2)
        self.assertEqual(exchanges([a, b], [a, c], correct)["net_loss"], -1)
