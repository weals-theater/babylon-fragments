"""BF-30 on invented queues. Exhaust the legal adjacent swaps."""
import unittest

from batch_transfer import Batch
from five_points import bounds, compare, defer, exchanges, orders, sensitivity


def hit(key, row, score=7, work="A", confirmed=True):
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
                    and left["score"] - right["score"] <= 5):
                pending.append(order[:k] + (b, a) + order[k + 2:])


class FivePointTests(unittest.TestCase):
    def setUp(self):
        self.ranked = [hit("a", 0, 8), hit("b", 0, 8), hit("c", 0),
                       hit("d", 0, work="B"), hit("e", 0, work="B"), hit("f", "x", 6),
                       hit("g", 2, 5), hit("h", "x", 5), hit("i", 3, 4),
                       hit("j", 4, 3), hit("k", 5, 2),
                       hit("l", 0, confirmed=False), hit("m", 6, confirmed=False)]

    def test_firsts_cross_five_points_but_cannot_chain_across_six_or_move_suffix(self):
        expected = dict(score="abcdefghijklm", tie="abdcefghijklm", one="adbfcegihjklm",
                        two="adfbgceijhklm", three="adfgbicejkhlm",
                        four="adfgibjcekhlm", five="adfgijbkcehlm",
                        default="adfgijkbcehlm")
        queues = orders(self.ranked[::-1])
        for rule, keys in expected.items():
            self.assertEqual("".join(h["id"] for h in queues[rule]), keys, rule)
        self.assertEqual(defer(self.ranked), queues["five"])

    def test_bounds_count_distinct_memberships_at_every_cutoff(self):
        legal = list(legal_orders(self.ranked))
        for budget in range(len(self.ranked) + 2):
            choices = {frozenset(order[:budget]) for order in legal}
            for wrong in ("", "adg", "bfhi", "abcdefghijklm"):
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
    def test_paired_losses_keep_the_same_order_across_works(self):
        def example(work, wrong_score):
            hits = [hit(f"{i:02x}", i // 2, 7, work) for i in range(20)]
            hits.append(hit("14", 10, wrong_score, work))
            correct = {h["id"]: (work, h["row"]) for h in hits[:-1]}
            return Batch(hits, correct)

        # At four points a wrong first replaces a correct repeat. At five
        # the next first replaces a wrong repeat, restoring the correct count.
        hits = [hit(f"{i:02x}", i, 9, "C") for i in range(18)]
        hits += [hit("12", 0, 8, "C"), hit("13", 1, 7, "C"),
                 hit("14", 18, 4, "C"), hit("15", 19, 3, "C")]
        correct = {h["id"]: ("C", h["row"]) for h in hits if h["id"] not in {"12", "14"}}
        result = sensitivity({"A": example("A", 3), "B": example("B", 2), "C": Batch(hits, correct)})
        self.assertEqual(result["works"]["A"]["joint"], {"-1,-1": 100})
        self.assertEqual(result["works"]["B"]["joint"], {"0,-1": 100})
        self.assertEqual(result["works"]["C"]["joint"], {"-1,0": 100})
        self.assertEqual(result["pooled"]["joint"], {"-2,-2": 100})
        self.assertEqual(result["pooled"]["vs_four"]["paired_counts"], {"1,0": 100})
        self.assertEqual(result["incoming_errors"], {"B": {"present_2": 100}})

    def test_correct_displacements_and_net_losses_differ(self):
        hits = [hit(f"{i:02x}", i // 2, 7) for i in range(20)]
        hits += [hit("14", 10, 2), hit("15", 11, 2)]
        correct = {h["id"]: ("A", h["row"]) for h in hits[:-1]}
        result = compare(Batch(hits, correct, frozenset(["15"])))
        self.assertEqual(result["four"]["correct"], 20)
        self.assertEqual(result["five"]["correct"], 19)
        self.assertEqual(result["vs_four"], dict(swaps=2, displaced=2, replacements=1,
                                                   net_loss=1, gained=1, lost=0))
        self.assertEqual(result["errors"], {"withdrawn_2": 1})
        self.assertEqual(result["counts"]["ceiling"], 11)

    def test_two_wrong_entrants_are_counted_separately(self):
        hits = [hit(f"{i:02x}", i // 2, 8) for i in range(20)]
        hits += [hit("14", 10, 3), hit("15", 11, 3)]
        correct = {h["id"]: ("A", h["row"]) for h in hits[:20]}
        report = compare(Batch(hits, correct, frozenset(["14"])), seed=0)
        self.assertEqual(report["errors"], {"withdrawn_3": 1, "present_3": 1})
        self.assertEqual(report["vs_score"]["net_loss"], 2)
        self.assertEqual(report["five"]["correct"], 18)

    def test_a_loss_already_present_at_four_points_is_not_new(self):
        hits = [hit(f"{i:02x}", i // 2, 7) for i in range(20)]
        hits += [hit("14", 10, 3), hit("15", 11, 2)]
        correct = {h["id"]: ("A", h["row"]) for h in hits if h["id"] != "14"}
        result = compare(Batch(hits, correct, frozenset()))
        self.assertEqual(result["vs_score"]["net_loss"], 1)
        self.assertEqual(result["vs_four"]["net_loss"], 0)
        self.assertEqual(result["errors"], {})

    def test_wrong_for_wrong_is_neutral_and_a_correct_replacement_has_negative_loss(self):
        a, b, c = hit("a", 1), hit("b", 1), hit("c", 2, 2)
        correct = {"a": ("A", 1)}
        self.assertEqual(exchanges([a, b], [a, c], correct),
                         dict(swaps=1, displaced=0, replacements=0, net_loss=0, gained=0, lost=0))
        correct["c"] = ("A", 2)
        self.assertEqual(exchanges([a, b], [a, c], correct)["net_loss"], -1)
