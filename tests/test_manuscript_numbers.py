"""BF-19 synthetic checks for manuscript numbering and context boundaries."""
import unittest

from neighbor_context import neighbors
from xi_split import Reading


def number(n, prime=False, prefix=None, suffix=None):
    return dict(number=n, hasPrime=prime, prefixModifier=prefix, suffixModifier=suffix)


def record(n, *, witness=1, labels=("i",), end=None, note=None, **modifiers):
    if n is None:
        line = dict(type="EmptyLine")
    elif end is not None:
        line = dict(type="TextLine", lineNumber=dict(
            type="LineNumberRange", start=number(n, **modifiers), end=number(end)))
    else:
        line = dict(type="TextLine", lineNumber=dict(type="LineNumber", **number(n, **modifiers)))
    return dict(manuscriptId=witness, labels=list(labels), line=line,
                paratext=[dict(type=note)] if note else [])


def links(*records, skip=(), spanning=()):
    lines = [dict(variants=[dict(manuscripts=[r])]) for r in records]
    readings = [Reading((i, 0, 0), ("P",), ("A", "B", "C"), i in spanning)
                for i in range(len(records)) if i not in skip]
    return neighbors(dict(lines=lines), readings)


A, B, C = ((i, 0, 0) for i in range(3))
NONE = (None, None)


class ManuscriptNumbers(unittest.TestCase):
    def test_number_order_ignores_display_order_and_allows_notes(self):
        for label in ("o", "r", "i", "ii", "iii", "iv", "v", "vi"):
            with self.subTest(label=label):
                records = [record(n, labels=(label,), prime=True, note="NoteLine")
                           for n in (3, 2, 1)]
                self.assertEqual(links(*records), {A: (B, None), B: (C, A), C: (None, B)})

    def test_no_crossing_witness_label_prime_or_number_gap(self):
        for other in (record(2, witness=2), record(2, labels=("ii",)), record(2, prime=True),
                      record(3), record(2, suffix="a"), record(2, prefix="a")):
            with self.subTest(other=other):
                self.assertEqual(links(record(1), other), {A: NONE, B: NONE})
        self.assertEqual(links(record(0), record(1)), {A: NONE, B: NONE})

    def test_empty_uncertain_and_compound_labels_are_ineligible(self):
        for labels in ((), ("r?",), ("i", "ii"), ("l.e.",), ("vii",)):
            with self.subTest(labels=labels):
                self.assertEqual(links(record(1, labels=labels), record(2, labels=labels)),
                                 {A: NONE, B: NONE})

    def test_filtered_duplicate_subline_and_range_still_reserve_addresses(self):
        for extra in (record(3), record(3, suffix="b"), record(2, end=5)):
            with self.subTest(extra=extra):
                self.assertEqual(links(record(3), record(4), extra, skip={2}),
                                 {A: NONE, B: NONE})

    def test_variant_and_manuscript_offsets_survive_filtering(self):
        edition = dict(lines=[
            dict(variants=[dict(manuscripts=[record(1, witness=2), record(1)])]),
            dict(variants=[dict(manuscripts=[record(2, witness=2)]), dict(manuscripts=[record(2)])]),
        ])
        first, second = (0, 0, 1), (1, 1, 0)
        readings = [Reading(key, ("P",), ("A", "B", "C"), False) for key in (first, second)]
        self.assertEqual(neighbors(edition, readings),
                         {first: (None, second), second: (first, None)})

    def test_ambiguous_numbering_disables_only_its_own_label(self):
        for bad in (record(None), record(9, end=7), record(8, prime=True, end=9)):
            with self.subTest(bad=bad):
                self.assertEqual(links(record(1), record(2), bad, skip={2}), {A: NONE, B: NONE})
                bad["labels"] = ["ii"]
                self.assertEqual(links(record(1), record(2), bad, skip={2}),
                                 {A: (None, B), B: (A, None)})

    def test_structural_paratext_blocks_both_directions(self):
        for mark in ("StateDollarLine", "RulingDollarLine", "LooseDollarLine"):
            with self.subTest(mark=mark):
                self.assertEqual(links(record(1), record(2, note=mark), record(3)),
                                 {A: NONE, B: NONE, C: NONE})

    def test_spanning_and_filtered_records_cannot_be_neighbors(self):
        records = [record(i) for i in (1, 2, 3)]
        self.assertEqual(links(*records, spanning={1}), {A: NONE, B: NONE, C: NONE})
        self.assertEqual(links(*records, skip={1}), {A: NONE, C: NONE})
