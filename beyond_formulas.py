"""BF-37. Screen the remaining BF-36 pairs without exporting readings."""
import argparse
from collections import defaultdict
from itertools import groupby
import json
from pathlib import Path
import re

import adjacent_passages as ap
import unplaced_fragments as pilot


STOP = {"colophon", "date", "catchline", "seal"}
RESUME = {"obverse", "reverse", "column", "top", "bottom", "left", "right", "edge"}
EXAMPLES = (("HS.452", "HS.453"), ("K.3654", "K.3794"), ("K.3794", "Sm.718"))

REVIEWED = {
    *EXAMPLES, ("Asb.c", "K.2106"), ("Asb.c", "K.6293"), ("Asb.c", "Rm-II.196"),
    ("K.155", "Sm.1055"), ("K.2106", "K.6067"), ("K.2106", "SU-1951.34"),
    ("K.7239", "Sm.1374"),
}


def body_rows(records, rows):
    """Keep masked rows as empty barriers, including within mixed-content tablets."""
    result = rows.copy()
    for key, record in records.items():
        hidden = False
        for n, line in enumerate(record["atf"].splitlines(), 1):
            heading = re.match(r"^@([a-z]+)", line)
            if heading:
                name = heading[1]
                if name in STOP or name in RESUME:
                    hidden = name in STOP
            if (hidden or key.startswith("Asb.")) and (key, n) in rows:
                result[key, n] = ()
    return result


def formula_types(rows):
    wanted = {key for pair in EXAMPLES for key in pair}
    by_doc = defaultdict(set)
    blocked = set()
    for (key, _), runs in rows.items():
        if key.startswith("Asb."):
            blocked.update(ap.grams(runs, 3))
        if key in wanted:
            by_doc[key].update(ap.grams(runs, 3))
    for a, b in EXAMPLES:
        blocked.update(by_doc[a] & by_doc[b])
    return blocked


def vocabulary(rows, identity, blocked):
    """Count documents before suppression, including those outside the pool."""
    owners = defaultdict(set)
    for (doc, _), runs in rows.items():
        for gram in ap.grams(runs, 3):
            owners[gram].add(identity[doc])
    return {t for t, docs in owners.items() if 2 <= len(docs) <= 5 and t not in blocked}


def specific(run, allowed):
    if len(set(run)) < 4:
        return False
    grams = [(i, run[i:i+3]) for i in range(len(run)-2) if run[i:i+3] in allowed]
    return any(j >= i+3 and a != b for i, a in grams for j, b in grams)


def rare_runs(rows, allowed):
    """Check every shared eight-reading seed, including alternatives to the longest."""
    index = defaultdict(list)
    found = {}
    for (doc, n), runs in sorted(rows.items()):
        for block, run in enumerate(runs, 1):
            for i in range(len(run)-7):
                entries = index[run[i:i+8]]
                for prev, m, slot, start in entries:
                    if prev == doc:
                        continue
                    other = rows[prev, m][slot-1]
                    size = 8
                    while (i+size < len(run) and start+size < len(other)
                           and run[i+size] == other[start+size]):
                        size += 1
                    if specific(run[i:i+size], allowed):
                        locator = (m, slot, start+1, n, block, i+1)
                        pair = prev, doc
                        found[pair] = min(found.get(pair, (0, ())), (-size, locator))
                entries.append((doc, n, block, i))
    return {p: (-length, loc) for p, (length, loc) in found.items()}


def focused(rows, blocks, allowed):
    triples = {k: ap.grams(runs, 3) & allowed for k, runs in rows.items()}
    windows = list(ap.windows(blocks))
    return (ap.scan(triples, windows), ap.scan(triples, windows, reverse=True),
            rare_runs(rows, allowed))


def partition(pool, original, body, rare):
    initial, _, long = original
    body_forward = pool & body[0].keys()
    body_single = pool & body[2].keys()
    kept = body_forward | body_single
    forward, backward, singles = rare
    aligned = pool & forward.keys()
    vetoed = aligned & backward.keys()
    primary = aligned - vetoed
    single = pool & singles.keys()
    if not (primary | single) <= kept:
        raise ValueError("A filtered match appeared without body evidence")
    excluded = kept - primary - single
    strongest = sorted(excluded, key=lambda p: (-len(initial.get(p, ())),
                                               -long.get(p, (0,))[0], p))[:1]
    return (dict(total=len(pool), no_body=len(pool-kept), body=len(kept),
                 body_forward=len(body_forward), body_single=len(body_single),
                 body_both=len(body_forward & body_single),
                 rare_forward=len(aligned), reversed=len(vetoed),
                 reversed_with_single=len(vetoed & single),
                 forward=len(primary), single=len(single), both=len(primary & single),
                 single_only=len(single-primary), survivors=len(primary | single),
                 rejected_body=len(excluded)), primary, single-primary, strongest)


def ordered(pairs, hits):
    forward, _, singles = hits
    return sorted(pairs, key=lambda p: (-len(forward.get(p, ())),
                                        -singles.get(p, (0,))[0], p))


def details(pair, hits, rows):
    forward, reverse, singles = hits
    a, b = pair
    windows = sorted(forward.get(pair, ()))
    size, loc = singles.get(pair, (0, None))
    lines = {(i, j) for m, n, k, l in windows for i, j in ((m, k), (n, l))}
    if loc:
        lines.add((loc[0], loc[3]))
    scores = [(i, j, len(pilot.line_pairs(rows[a, i]) & pilot.line_pairs(rows[b, j])))
              for i, j in sorted(lines)]
    return dict(ids=pair, windows=windows, reverse=len(reverse.get(pair, ())),
                run=size, locator=loc, pair_scores=scores)


def controls(cases, blocked):
    rows, blocks = {}, {}
    for i, case in enumerate(cases):
        blocks[i] = list(range(len(case["lines"])))
        for n, line in enumerate(case["lines"]):
            rows[i, n] = tuple(tuple(g) for keep, g in groupby(line, key=bool) if keep)
    ids = {i: c["witness"] for i, c in enumerate(cases)}
    hits = focused(rows, blocks, vocabulary(rows, ids, blocked))

    def different(i, j):
        a, b = cases[i], cases[j]
        return (a["chapter"] != b["chapter"] and
                {a["witness"], a["group"]}.isdisjoint({b["witness"], b["group"]}))

    return pilot.counts(*({p: v for p, v in h.items() if different(*p)} for h in hits))


def ending_audit(records):
    """Post-review F66 specificity check on sign codes. Never used in selection."""
    def endings(doc):
        return [line.split()[-9:] for line in doc["signs"].splitlines()]

    # These are one-based rows 54–55 and 2–3 of the frozen signs fields.
    left = endings(records["K.3683"])[53:55]
    right = endings(records["K.6552"])[1:3]
    if (len(left) != 2 or len(right) != 2 or any(len(r) != 9 for r in left + right)):
        raise ValueError("Check the alignment of the two F66 endings")

    def key(row):
        # Slot seven is supplied in one line and a pronoun variant in the other.
        return row[:6] + row[7:]

    first, second = map(key, left)
    if [first, second] != list(map(key, right)):
        raise ValueError("F66 sign codes changed outside the two masked positions")
    available = 0
    matches = []
    for doc, record in records.items():
        if not record["signs"]:
            continue
        available += 1
        previous = False
        for n, row in enumerate(endings(record), 1):
            if previous and key(row) == second:
                matches.append((doc, n-1, n))
            previous = key(row) == first
    return dict(available=available, matches=sorted(matches))


def run(archive, control_file):
    excluded = set(pilot.checked(pilot.MASK, pilot.MASK_HASH).decode().splitlines())
    records = pilot.retained(json.loads(pilot.checked(archive, pilot.ARCHIVE)), excluded)
    cases = json.loads(pilot.checked(control_file, pilot.CONTROLS))["passages"]
    rows, blocks, stats = ap.parse({k: d["atf"] for k, d in records.items()})
    if len(records) != 22563 or stats["balance"]:
        raise ValueError("BF-36 archive coverage changed")
    original = pilot.search(rows, blocks)
    tiers = {k: pilot.tier(d) for k, d in records.items()}

    def tier_for(pair):
        return min((tiers[k] for k in pair), key=("bare", "genre", "other").index)

    pool = set()
    prior = set()
    for tier in ("bare", "genre"):
        subset = [{p: v for p, v in h.items() if tier_for(p) == tier}
                  for h in original]
        pool.update(subset[0])
        pool.update(subset[2])
        prior.update(r["ids"] for r in pilot.review(rows, subset, 3, 2)["records"])
    if len(pool) != 6490 or prior != REVIEWED or not prior <= pool:
        raise ValueError("BF-36 selection changed")
    blocked = formula_types(rows)
    allowed = vocabulary(rows, {k: k for k in records}, blocked)
    bodies = body_rows(records, rows)
    body = pilot.search(bodies, blocks)
    rare = focused(bodies, blocks, allowed)
    counts, first, second, strongest = partition(pool-prior, original, body, rare)
    development, f, s, _ = partition(prior, original, body, rare)
    queues = {}
    for name, pairs in (("forward", first), ("single_only", second)):
        queues[name] = [dict(tier=tier_for(p), **details(p, rare, bodies))
                        for p in ordered(pairs, rare)]
    return dict(counts=counts, suppressed_types=len(blocked), rare_types=len(allowed),
                queues=queues, controls=controls(cases, blocked), development=development,
                prior_retained=sorted(f | s), post_review_f66=ending_audit(records),
                excluded_example=[details(p, original, rows) for p in strongest])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("control_file", type=Path)
    print(json.dumps(run(**vars(parser.parse_args())), indent=2, sort_keys=True))
