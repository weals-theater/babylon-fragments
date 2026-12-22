"""BF-04. Local, conservative ATF screen. Emit counts and locators only."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha1
from itertools import product
import json
from pathlib import Path
from random import Random
import re
from statistics import median

BLOB = "318d172babc654ac04866f2bdd4b75c6e618f466"
EXCLUDE = {"BM.128072", "K.10395", "K.11094", "K.11098", "1881,0204.260",
           "1880,0719.189", "1848,0720.121"}
SIGN = re.compile(r"[a-wy-zA-WY-ZšŠṣṢṭṬḫḪĝʾāâēêīîūû]+[₀-₉]*")
HEADER = re.compile(r"^\S+\.\s+(.+)$")
SHIFT = {"%sux", "%sb", "%es", "%akk"}


def load(path):
    raw = Path(path).read_bytes()
    if sha1(f"blob {len(raw)}\0".encode() + raw).hexdigest() != BLOB:
        raise ValueError("Wrong input. Use the pinned eBL example file.")
    records = json.loads(raw)
    texts = {r["_id"]: r["atf"] for r in records}
    if len(texts) != 1000 or len(records) != 1000 or not EXCLUDE <= texts.keys():
        raise ValueError("Expected 1,000 unique records and all exclusions")
    return {k: v for k, v in texts.items() if k not in EXCLUDE}


def parse_body(body):
    """Return runs and a row-level rejection reason. Fail closed on unsupported syntax."""
    words = body.split()
    if words and words[0] in SHIFT:
        words = words[1:]
    if any(c in word for word in words for c in "()<>|/&$%"):
        return (), "complex"
    opened = False
    runs, current = [], []
    for word in words:
        touched = opened
        for char in word:
            if char in "[]":
                if (char == "[") == opened:
                    return (), "balance"
                opened = char == "["
                touched = True
        pieces = re.split(r"[.-]", word)
        if not touched and all(SIGN.fullmatch(piece) for piece in pieces):
            current.extend(pieces)
        elif current:
            runs.append(tuple(current))
            current = []
    if opened:
        return (), "balance"
    if current:
        runs.append(tuple(current))
    return tuple(runs), "usable" if runs else "empty"


def parse(texts):
    """Map raw 1-based ATF rows to runs, retaining barrier slots for each document."""
    stats, rows, blocks = Counter(), {}, {}
    for doc, atf in sorted(texts.items()):
        slots = []
        for n, line in enumerate(atf.splitlines(), 1):
            if line.startswith(("#", "//")):
                stats["metadata"] += 1
                continue
            if not line.strip() or line.startswith(("@", "$")):
                slots.append(None)
                stats["structural"] += 1
                continue
            m = HEADER.fullmatch(line)
            if not m:
                raise ValueError(f"Unsupported row {doc} {n}")
            rows[doc, n], reason = parse_body(m[1])
            stats[reason] += 1
            slots.append(n)
        blocks[doc] = slots
    stats["records"] = len(blocks)
    stats["text_rows"] = len(rows)
    for length in (1, 3, 6):
        active = [(d, n) for (d, n), runs in rows.items()
                  if any(len(run) >= length for run in runs)]
        stats[f"records_ge_{length}"] = len({d for d, n in active})
        stats[f"rows_ge_{length}"] = len(active)
    return rows, blocks, stats


def grams(runs, size):
    return {r[i:i+size] for r in runs for i in range(len(r) - size + 1)}


def windows(blocks, rng=None):
    """Keep structural slots fixed. Empty candidate rows move with the other rows."""
    for doc, slots in blocks.items():
        if rng is not None:
            order = [n for n in slots if n is not None]
            rng.shuffle(order)
            pool = iter(order)
            slots = [None if n is None else next(pool) for n in slots]
        for a, b in zip(slots, slots[1:]):
            if a is not None and b is not None:
                yield doc, a, b


def triplet_index(rows):
    features = {key: grams(runs, 3) for key, runs in rows.items()}
    owners = defaultdict(set)
    for (doc, _), values in features.items():
        for value in values:
            owners[value].add(doc)
    # A triplet exclusive to one document cannot produce a cross-document match.
    return {key: [t for t in values if len(owners[t]) > 1]
            for key, values in features.items()}


def scan(features, slots, reverse=False):
    """Return distinct pairs of windows keyed by sorted record IDs."""
    postings = defaultdict(list)
    hits = defaultdict(set)
    for doc, a, b in slots:
        keys = product(features[doc, a], features[doc, b])
        for x, y in keys:
            if x == y or len(set(x + y)) < 4:
                continue
            for prev, i, j in postings.get((y, x) if reverse else (x, y), ()):
                if prev != doc:
                    hits[prev, doc].add((i, j, a, b))
            postings[x, y].append((doc, a, b))
    return hits


def single_line(rows):
    """Seed every exact six-gram and extend right before testing diversity."""
    postings = defaultdict(list)
    hits = {}
    for (doc, n), runs in sorted(rows.items()):
        for block, run in enumerate(runs, 1):
            for start in range(len(run) - 5):
                seed = run[start:start + 6]
                for other, m, ri, pos in postings[seed]:
                    if doc == other:
                        continue
                    ref = rows[other, m][ri - 1]
                    k = 6
                    while (start + k < len(run) and pos + k < len(ref) and
                           run[start+k] == ref[pos+k]):
                        k += 1
                    if len(set(run[start:start+k])) < 4:
                        continue
                    candidate = (k, (m, ri, pos+1, n, block, start+1))
                    # Prefer longer matches, then the earliest pair of positions.
                    old = hits.get((other, doc))
                    if old is None or k > old[0] or (k == old[0] and candidate[1] < old[1]):
                        hits[other, doc] = candidate
                postings[seed].append((doc, n, block, start))
    return hits


def run(texts):
    rows, blocks, stats = parse(texts)
    features = triplet_index(rows)
    actual = list(windows(blocks))
    with_triplet = {key for key, runs in rows.items() if any(len(r) >= 3 for r in runs)}
    pairable = [d for d, a, b in actual if (d, a) in with_triplet and (d, b) in with_triplet]
    forward = scan(features, actual)
    reverse = scan(features, actual, True)
    singles = single_line(rows)
    rng = Random(192712)
    counts = [len(scan(features, windows(blocks, rng))) for _ in range(100)]
    ordered_only = forward.keys() - reverse.keys()
    stats.update(eligible_slots=len(actual),
                 pairable_records=len(set(pairable)), pairable_windows=len(pairable),
                 primary_records=len({d for pair in forward for d in pair}),
                 forward_only_pairs=len(ordered_only),
                 forward_only_windows=sum(len(forward[p]) for p in ordered_only),
                 forward_only_and_single=len(ordered_only & singles.keys()),
                 retained_tokens=sum(len(r) for runs in rows.values() for r in runs),
                 possible_id_pairs=len(blocks)*(len(blocks)-1)//2,
                 two_line_pairs=len(forward), two_line_windows=sum(map(len, forward.values())),
                 reverse_pairs=len(reverse), reverse_windows=sum(map(len, reverse.values())),
                 forward_and_reverse=len(forward.keys() & reverse.keys()),
                 single_pairs=len(singles), single_and_forward=len(singles.keys() & forward.keys()),
                 single_only=len(singles.keys() - forward.keys()))
    first = sorted(forward, key=lambda p: (-len(forward[p]), p))[:10]
    second = sorted(singles.keys() - forward.keys(), key=lambda p: (-singles[p][0], p))[:5]
    return dict(counts=stats, shuffle=dict(frequency=Counter(counts), median=median(counts),
                mean=sum(counts)/len(counts), low=min(counts), high=max(counts)),
                primary=[dict(ids=p, windows=len(forward[p]), locations=sorted(forward[p]),
                              reverse=len(reverse.get(p, ())), longest=singles.get(p, (0,))[0])
                         for p in first],
                secondary_only=[dict(ids=p, length=singles[p][0], location=singles[p][1])
                                for p in second])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fragments_json", type=Path)
    print(json.dumps(run(load(parser.parse_args().fragments_json)), indent=2, sort_keys=True))
