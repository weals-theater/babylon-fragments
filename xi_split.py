"""BF-10. Separate changes in query eligibility from changes in ranking."""
import argparse
from collections import Counter
import json
from pathlib import Path
from typing import NamedTuple

import tablet_readings as bf06
from pair_support import DIGESTS, check_split, choose


class Reading(NamedTuple):
    key: tuple
    family: tuple
    tokens: tuple
    spanning: bool

    @property
    def row(self):
        return self.key[0]


def spans(items):
    return any(item["type"] in ("Column", "LineBreak") or
               any(p["type"] == "InWordNewline" for p in item.get("parts", ()))
               for item in items)


def collect(edition, *, group=bf06.family, exclude=(), minimum_pairs=2):
    """Use original array positions even when neighboring records drop out."""
    if minimum_pairs < 1:
        raise ValueError("minimum_pairs must be positive")
    families = {m["id"]: group(m) for m in edition["manuscripts"]
                if m["type"] == "Library" and m["id"] not in exclude}
    readings = []
    counts = Counter()
    for row, line in enumerate(edition["lines"]):
        for v, variant in enumerate(line["variants"]):
            for i, record in enumerate(variant["manuscripts"]):
                if record["manuscriptId"] in exclude:
                    counts["excluded_witness"] += 1
                    continue
                family = families.get(record["manuscriptId"])
                if family is None:
                    counts["non_library"] += 1
                    continue
                if record["omittedWords"]:
                    counts["omissions"] += 1
                    continue
                items = record["line"]["content"]
                counts["empty"] += not items
                spanning = spans(items)
                counts["spanning"] += spanning
                tokens = tuple(s for word in items for s in bf06.literal(word))
                if len(bf06.features(tokens)) < minimum_pairs:
                    counts["short_including_empty"] += 1
                    continue
                readings.append(Reading((row, v, i), family, tokens, spanning))
    return readings, counts


def trials(readings, provenance):
    """Use every outside reading as a reference, including non-queries."""
    def group(r):
        return r.family[0] if provenance else r.family

    outcomes = {}
    for q in readings:
        pool = [(r.row, r.tokens) for r in readings if group(q) != group(r)]
        if any(row == q.row for row, _ in pool):
            absent = [(row, tokens) for row, tokens in pool if row != q.row]
            outcomes[q.key] = choose(q.tokens, pool), choose(q.tokens, absent)
    return outcomes


def summary(results, keys):
    counts = Counter(queries=len(keys), rows=len({k[0] for k in keys}),
                     correct=0, wrong=0, tie=0, below=0, alerts=0,
                     correct_kept=0, wrong_kept=0, alerts_kept=0)
    for k in keys:
        best, absent = results[k]
        if best.row is None:
            counts["tie" if best.score >= 2 else "below"] += 1
        else:
            label = "correct" if best.row == k[0] else "wrong"
            counts[label] += 1
            counts[label + "_kept"] += best.supported
        counts["alerts"] += absent.row is not None
        counts["alerts_kept"] += absent.supported
    return counts


def decision(best):
    """A different wrong row is a change. A new score on the same row is not."""
    if best.row is not None:
        return best.row
    return "tie" if best.score >= 2 else "below"


def contrast(before, after, panel, retained):
    if not after.keys() <= before.keys():
        raise ValueError("Stricter condition introduced a new query")
    lost = before.keys() - after.keys()
    changes = Counter(excluded=len(lost - retained), no_counterpart=len(lost & retained),
                      changed=0, correct_gained=0, correct_lost=0, absent_changed=0)
    for k in panel:
        a, b = before[k], after[k]
        changes["changed"] += decision(a[0]) != decision(b[0])
        was_correct, now_correct = a[0].row == k[0], b[0].row == k[0]
        changes["correct_gained"] += now_correct and not was_correct
        changes["correct_lost"] += was_correct and not now_correct
        changes["tie_to_wrong"] += (decision(a[0]) == "tie" and
                                    b[0].row is not None and not now_correct)
        changes["absent_changed"] += decision(a[1]) != decision(b[1])
        changes["alerts_gained"] += a[1].row is None and b[1].row is not None
        changes["alerts_lost"] += a[1].row is not None and b[1].row is None
    return changes


def check_endpoint(counts, expected):
    fields = ("eligible", "queries", "rows", "correct", "wrong", "alerts",
              "correct_kept", "wrong_kept", "alerts_kept")
    if tuple(counts[k] for k in fields) != expected:
        raise ValueError("Published XI endpoint failed to reproduce")


def missing_work(panel, conditions, controls):
    """Compare every decision on the fixed Ištar pool before reporting totals."""
    reference = None
    for readings in conditions:
        answers = {q.key: choose(q.tokens, controls) for q in readings if q.key in panel}
        if answers.keys() != panel or (reference is not None and reference != answers):
            raise ValueError("The missing-work control changed")
        reference = answers
    if not reference:
        raise ValueError("Missing-work control has no queries")
    return dict(queries=len(panel), references=len(controls),
                alerts=sum(d.row is not None for d in reference.values()),
                alerts_kept=sum(d.supported for d in reference.values()))


def run(folder):
    xi, other = [bf06.read_snapshot(folder / (k + ".json"), DIGESTS[k])
                 for k in ("XI", "ishtar")]
    check_split([xi, other])
    readings, audit = collect(xi)
    strict = [r for r in readings if not r.spanning]
    conditions = {"family_keep": readings, "provenance_drop": strict,
                  "family_drop": strict, "provenance_keep": readings}
    endpoints = {"family_keep": (513, 385, 165, 175, 49, 107, 138, 22, 48),
                 "provenance_drop": (506, 106, 42, 57, 7, 18, 38, 5, 10)}
    results, full = {}, {}
    for name, pool in conditions.items():
        data = trials(pool, provenance=name.startswith("provenance"))
        results[name] = data
        full[name] = dict(eligible=len(pool), **summary(data, data.keys()))
        if name in endpoints:
            check_endpoint(full[name], endpoints[name])

    panel = set.intersection(*(set(d) for d in results.values()))
    if not panel:
        raise ValueError("No common queries")
    fixed = {name: summary(data, panel) for name, data in results.items()}
    contrasts = {}
    for start, end in (("family_keep", "family_drop"), ("provenance_keep", "provenance_drop"),
                       ("family_keep", "provenance_keep"), ("family_drop", "provenance_drop")):
        contrasts[start + "_to_" + end] = contrast(
            results[start], results[end], panel, {r.key for r in conditions[end]})

    groups = {}
    for origin in sorted({r.family[0] for r in readings}):
        keys = {r.key for r in readings if r.family[0] == origin}
        before = {k: v for k, v in results["family_keep"].items() if k in keys}
        after = {k: v for k, v in results["provenance_drop"].items() if k in keys}
        groups[origin] = dict(full_family=len(before), common=len(keys & panel),
                              **contrast(before, after, keys & panel, {r.key for r in strict}))
    refs, _ = bf06.prepare(other, keep_tokens=True, skip_omitted=True)
    control = missing_work(panel, conditions.values(), [(r, t) for _, r, t in refs])
    return dict(audit=audit, full=full, common=fixed, contrasts=contrasts,
                by_provenance=groups, missing_work=control)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory containing XI.json and ishtar.json")
    print(json.dumps(run(parser.parse_args().folder), ensure_ascii=False, indent=2))
