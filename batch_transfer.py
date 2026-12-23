"""BF-24. Test the default batch search on previously unused displays."""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
from typing import NamedTuple

from match import order_batch, rank_batch
from pair_support import DIGESTS, check_split
from row_diversity import variants
from short_neighbors import prepare
from tablet_readings import read_snapshot
from top_twenty import BUDGET, Suggestion, assignment, build_queues, order
from two_sided_context import trials
from withdrawal_across_works import screen

REGISTER = Path(__file__).parent / "studies" / "batch-transfer" / "inputs.json"
NEW = ("elevation", "adapa", "dialogue", "ox", "address", "queen", "hymn",
       "erish", "gula2", "maqlu")
LATER = ("creation2", "erra2", "ludlul2")
ARMS = ("present", "mixed", "missing_row")


def adjacent(reading, panel, available):
    return [" ".join(available[k].tokens) if k in available else None
            for k in panel.links[reading.key]]


def cases(name, panel, control, ids, arm):
    """Remove the answer from centers and context before building search inputs."""
    for index, q in enumerate(panel.centers):
        outside = [r for r in panel.centers if r.family != q.family]
        if not any(r.row == q.row for r in outside):
            continue
        if arm == "missing_work":
            work, source, refs, available = "XI", control, control.centers, control.context
        else:
            remove = q.row if arm == "missing_row" else None
            work, source = name, panel
            refs = [r for r in outside if r.row != remove]
            available = panel.outside(q.family, remove)
        yield dict(id=ids[index][0].hex(), work=work, query=[" ".join(q.tokens)],
                   query_neighbors=adjacent(q, panel, panel.context),
                   candidates={str(i): [" ".join(r.tokens)] for i, r in enumerate(refs)},
                   candidate_rows={str(i): r.row for i, r in enumerate(refs)},
                   candidate_neighbors={str(i): adjacent(r, source, available)
                                        for i, r in enumerate(refs)})


class Batch(NamedTuple):
    hits: list
    correct: dict
    withdrawn: frozenset = frozenset()


def verify(hits, reference):
    """Compare every prediction, including the tail, against BF-21 through BF-23."""
    baseline = order(reference.items, priority=True)
    expected = {k: items for k, items, _ in variants(baseline)}
    for key, ranked in (("baseline", order_batch(hits, diversity=False)),
                        ("confirmed_firsts", hits)):
        actual = [Suggestion(bytes.fromhex(h["id"]), h["score"], h["confirmed"],
                             (h["work"], h["row"])) for h in ranked]
        if actual != expected[key]:
            raise ValueError("Batch predictions differ from the frozen comparison")


def search(name, panel, control, offset):
    ids = [assignment(offset + i) for i in range(len(panel.centers))]
    masked = {key.hex() for key, mask in ids if mask}
    hits = {arm: rank_batch(cases(name, panel, control, ids, arm))
            for arm in ("present", "missing_row", "missing_work")}
    hits["mixed"] = order_batch([h for h in hits["present"] if h["id"] not in masked] +
                                [h for h in hits["missing_row"] if h["id"] in masked])
    # Labels are attached only after production searches and the mask assignment.
    sample = list(trials(panel, control))
    reference = build_queues(name, sample, ids)
    groups = {}
    for arm, queue in reference.items():
        verify(hits[arm], queue)
        groups[arm] = Batch(hits[arm], {k.hex(): v for k, v in queue.correct.items()},
                            frozenset(k.hex() for k in queue.withdrawn))
    return groups, dict(queries=len(sample), rows=len({t.row for t in sample}),
                        masked=len(reference["mixed"].withdrawn))


def compare(batch, seed=None):
    """Reorder first and evaluate both prefixes against the same private labels."""
    hits, correct, withdrawn = batch
    if seed is not None:
        prefix = f"BF23:{seed}:".encode("ascii")

        def alternate(key):
            return sha256(prefix + bytes.fromhex(key)).hexdigest()

        hits = [dict(h, id=alternate(h["id"])) for h in hits]
        correct = {alternate(k): row for k, row in correct.items()}
        withdrawn = {alternate(k) for k in withdrawn}
    if len({h["id"] for h in hits}) != len(hits):
        raise ValueError("Repeated tie ID")
    old = order_batch(hits, diversity=False)[:BUDGET]
    new = order_batch(hits)[:BUDGET]

    def locations(selected):
        return [correct[h["id"]] for h in selected if h["id"] in correct]

    before, after = locations(old), locations(new)
    return dict(available=len(hits), recoverable=len(correct),
                confirmed=sum(h["confirmed"] for h in hits),
                confirmed_errors=sum(h["confirmed"] and h["id"] not in correct for h in hits),
                reviews=len(new), baseline_correct=len(before), correct=len(after),
                baseline_withdrawn=sum(h["id"] in withdrawn for h in old),
                withdrawn=sum(h["id"] in withdrawn for h in new),
                baseline_rows=len(set(before)), rows=len(set(after)),
                gained=len(set(after) - set(before)), lost=len(set(before) - set(after)))


def totals(reports):
    result = Counter()
    for report in reports:
        result.update(report)
    return result


def tie_ranges(batches):
    rows, calls = [], []
    for seed in range(100):
        stats = totals(compare(b, seed) for b in batches)
        rows.append(stats["rows"] - stats["baseline_rows"])
        calls.append(stats["correct"] - stats["baseline_correct"])
    return dict(rows=[min(rows), max(rows)], correct=[min(calls), max(calls)],
                declines=sum(d < 0 for d in calls))


def combine(batches):
    hits, labels, withdrawn = [], {}, set()
    for batch in batches:
        hits.extend(batch.hits)
        labels.update(batch.correct)
        withdrawn.update(batch.withdrawn)
    return Batch(hits, labels, frozenset(withdrawn))


def summarize(groups):
    works = {name: {arm: compare(g[arm]) for arm in ARMS} for name, g in groups.items()}
    pooled = {arm: totals(w[arm] for w in works.values()) for arm in ARMS}
    present = [g["present"] for g in groups.values()]
    mixed = [g["mixed"] for g in groups.values()]
    global_queue = combine(present)
    xi = combine(g["missing_work"] for g in groups.values())
    ties = dict(present=tie_ranges(present), mixed=tie_ranges(mixed),
                global_twenty=tie_ranges([global_queue]))
    return dict(per_work=pooled, works=works, global_twenty=compare(global_queue),
                missing_work=compare(xi), ties=ties)


def load(folder):
    registry = json.loads(REGISTER.read_text(encoding="utf-8"))
    if tuple(registry) != NEW + LATER:
        raise ValueError("Input order changed")
    witnesses, panels, audit = [], {}, {}
    for name, meta in {**registry, "XI": dict(sha256=DIGESTS["XI"], exclude_library_ids=[])}.items():
        edition = read_snapshot(folder / (name + ".json"), meta["sha256"])
        witnesses.append(dict(manuscripts=edition["manuscripts"]))
        exclude = meta["exclude_library_ids"]
        panels[name] = prepare(edition, exclude=exclude)
        if name != "XI":
            _, audit[name] = screen(edition, exclude)
        del edition
    check_split(witnesses)
    control = panels.pop("XI")
    if len(control.centers) != 506:
        raise ValueError("Missing-work control changed")
    return panels, control, audit


def run(folder):
    panels, control, audit = load(folder)
    offset = 0
    groups = {}
    for name, panel in panels.items():
        groups[name], counts = search(name, panel, control, offset)
        audit[name].update(counts)
        offset += len(panel.centers)
    new = summarize({name: groups[name] for name in NEW})
    related = summarize({name: groups[name] for name in LATER})
    primary = new["per_work"]["present"]
    works = [w["present"] for w in new["works"].values()]
    improved = sum(w["rows"] > w["baseline_rows"] for w in works)
    opportunities = sum(w["confirmed"] > BUDGET for w in works)
    passed = (primary["rows"] - primary["baseline_rows"] >= 10 and improved >= 2
              and primary["correct"] >= primary["baseline_correct"])
    return dict(prediction_met=passed if opportunities >= 2 else None,
                improved=improved, opportunities=opportunities,
                new=new, related=related, audit=audit)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with 13 target displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
