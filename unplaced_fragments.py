"""BF-36. Search a frozen eBL archive. Report counts and review locators only."""
import argparse
from collections import Counter
from hashlib import sha256
from itertools import groupby
from math import comb
import json
from pathlib import Path

import adjacent_passages as passages
from match import pairs

ARCHIVE = "4e970d8713315ca9559fb9dfd79956d5b19b1debb9941c22f8bed0339745d753"
CONTROLS = "3dfcc07a396a0c35f89cc03fd3db8f00ced8b4c48dc1857e9a35e03965317211"
MASK = Path(__file__).resolve().parent / "studies/unplaced-fragments/excluded.txt"
MASK_HASH = "a2ba4ff01a19257fd255216a6f2aecdf3f8377c5dbd61ce87e9b3e55aa64efe6"


def checked(path, digest):
    raw = Path(path).read_bytes()
    if sha256(raw).hexdigest() != digest:
        raise ValueError(f"Wrong BF-36 input: {Path(path).name}")
    return raw


def retained(records, excluded):
    ids = Counter(d["_id"] for d in records)
    if not excluded <= ids.keys() or any(ids[k] > 1 for k in ids.keys() - excluded):
        raise ValueError("Unresolved duplicate or stale exclusion")
    return {d["_id"]: d for d in records if d["_id"] not in excluded}


def tier(record):
    """Use the archival fields for review strata, never for scoring."""
    if (record["publication"] or record["editedInOraccProject"]
            or record["traditional_reference"] or record["introduction"]["text"]
            or record["notes"]["text"]):
        return "other"
    return "genre" if record["genres"] else "bare"


def search(rows, blocks):
    features = passages.triplet_index(rows)
    windows = list(passages.windows(blocks))
    forward = passages.scan(features, windows)
    reverse = passages.scan(features, windows, reverse=True)
    singles = passages.single_line(rows)
    return forward, reverse, singles


def counts(forward, reverse, singles):
    return dict(forward=len(forward), windows=sum(map(len, forward.values())),
                reverse=len(reverse), reversed_windows=sum(map(len, reverse.values())),
                both=len(forward.keys() & reverse.keys()),
                forward_only=len(forward.keys() - reverse.keys()),
                singles=len(singles), single_only=len(singles.keys() - forward.keys()))


def shortlist(scores, limit):
    """Higher is better. Report all ties at the last retained score."""
    # Sort IDs first so equal scores are independent of hash order.
    chosen = sorted(sorted(scores), key=scores.get, reverse=True)
    kept = chosen[:limit]
    boundary = scores[kept[-1]] if kept else None
    return kept, dict(eligible=len(scores),
                      tied=sum(s == boundary for s in scores.values()),
                      tied_kept=sum(scores[p] == boundary for p in kept))


def line_pairs(runs):
    return pairs([" ? ".join(" ".join(run) for run in runs)]).keys()


def review(rows, hits, limit, secondary):
    forward, reverse, singles = hits
    first = {p: (len(forward[p]), singles.get(p, (0,))[0])
             for p in forward.keys() - reverse.keys()}
    other = {p: singles[p][0] for p in singles.keys() - forward.keys()}
    main, primary = shortlist(first, limit)
    extra, single = shortlist(other, secondary)
    records = []
    for p in main + extra:
        a, b = p
        windows = sorted(forward.get(p, ()))
        length, point = singles.get(p, (0, None))
        compared = [(i, k) for i, j, k, l in windows] + [(j, l) for i, j, k, l in windows]
        if point:
            compared.append((point[0], point[3]))
        scores = [(i, j, len(line_pairs(rows[a, i]) & line_pairs(rows[b, j])))
                  for i, j in sorted(set(compared))]
        records.append(dict(ids=p, windows=windows, reversed=len(reverse.get(p, ())),
                            run=length, locator=point, pair_scores=scores))
    return dict(primary=primary, single=single, records=records)


def screen(records):
    rows, blocks, stats = passages.parse({k: r["atf"] for k, r in records.items()})
    if stats["balance"]:
        raise ValueError("Inspect unbalanced rows before searching")
    hits = search(rows, blocks)
    labels = {k: tier(r) for k, r in records.items()}
    population = Counter(labels.values())
    result = dict(parser=stats, records=population,
                  eligible_pairs=comb(len(records), 2) - comb(population["other"], 2))
    priority = ("bare", "genre", "other")

    def queue(pair):
        return min((labels[k] for k in pair), key=priority.index)

    for name in priority:
        subset = [{p: v for p, v in h.items() if queue(p) == name}
                  for h in hits]
        limits = (1, 0) if name == "other" else (3, 2)
        result[name] = dict(**counts(*subset), **review(rows, subset, *limits))
    return result


def control(passages_in):
    """An alert between two different chapters cannot prove work identity."""
    blocks, rows = {}, {}
    for i, case in enumerate(passages_in):
        blocks[i] = list(range(len(case["lines"])))
        for j, line in enumerate(case["lines"]):
            rows[i, j] = tuple(tuple(run) for keep, run in groupby(line, key=bool) if keep)

    def different(i, j):
        a, b = passages_in[i], passages_in[j]
        return (a["chapter"] != b["chapter"] and
                {a["group"], a["witness"]}.isdisjoint({b["group"], b["witness"]}))

    valid = [{p: v for p, v in h.items() if different(*p)} for h in search(rows, blocks)]
    return dict(passages=len(blocks), chapters=len({d["chapter"] for d in passages_in}),
                comparisons=sum(different(i, j) for i in blocks for j in range(i)),
                **counts(*valid))


def run(archive, controls):
    excluded = set(checked(MASK, MASK_HASH).decode().splitlines())
    records = json.loads(checked(archive, ARCHIVE))
    surviving = retained(records, excluded)
    return dict(input_records=len(records), excluded_ids=len(excluded),
                excluded_records=len(records) - len(surviving),
                archive=screen(surviving),
                controls=control(json.loads(checked(controls, CONTROLS))["passages"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    parser.add_argument("controls", type=Path)
    print(json.dumps(run(**vars(parser.parse_args())), indent=2, sort_keys=True))
