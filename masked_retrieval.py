"""BF-05. Hide one known eBL code, remove its source, count alternative hits."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha1
import json
from pathlib import Path
import re

from match import pairs, rank

BLOB = "318d172babc654ac04866f2bdd4b75c6e618f466"
EXPOSED = {"BM.128072", "K.10395"}
MENTION = re.compile(r"(?<!\w)(?:(?:K|BM|DT|CBS)\.\d+(?:\.A)?|\d{4},\d{4}\.\d+)(?!\w)")


def load(path):
    data = Path(path).read_bytes()
    if sha1(f"blob {len(data)}\0".encode() + data).hexdigest() != BLOB:
        raise ValueError("Expected the exact eBL example used in BF-05")
    return json.loads(data)


def clean_row(line, exported):
    """Conservative screen for the pinned snapshot. Return a row or a rejection."""
    label, sep, body = line.partition(". ")
    if not sep or not re.fullmatch(r"(?:[A-Za-z]\+)?\d+'?[a-z]?", label):
        return "label"
    body = body.removeprefix("[...] ").removesuffix(" [...]")
    units = re.split(r"[ .-]", body)
    if any(not u or not u[0].isalpha() or not re.fullmatch(r"[^\W\d_]+[₀-₉]*", u)
           for u in units):
        return "markup_or_complex"
    codes = exported.split()
    if len(units) != len(codes) or any((u in ("x", "X")) != (s == "X")
                                       for u, s in zip(units, codes)):
        return "alignment"
    return tuple(s if re.fullmatch(r"ABZ\d+[a-z]?", s) else "?" for s in codes)


def parse(row, counts):
    text = [s for s in row["atf"].splitlines() if s and not s.startswith(("@", "$", "#", "//"))]
    signs = row["signs"].split("\n")
    if len(text) != len(signs):
        raise ValueError("Row count mismatch")
    accepted = []
    for line, code in zip(text, signs):
        cleaned = clean_row(line, code)
        if isinstance(cleaned, str):
            counts[cleaned] += 1
        else:
            counts["accepted"] += 1
            counts["masked_slots"] += cleaned.count("?")
            accepted.append(cleaned)
    return accepted


def windows(lines, size):
    for line in lines:
        for i in range(len(line) - size + 1):
            span = line[i:i + size]
            if "?" not in span:
                yield span


def components(records, parsed):
    """Block even tenuous links, accepting overexclusion. No features returned."""
    ids = {r["_id"]: i for i, r in enumerate(records)}
    parent = list(range(len(records)))

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def link(i, j):
        parent[root(i)] = root(j)

    first = {}
    for i, r in enumerate(records):
        for field in ("cdliNumber", "bmIdNumber"):
            value = r["externalNumbers"].get(field)
            if value:
                link(i, first.setdefault((field, value), i))
        for field in ("atf", "signs"):
            if r[field].strip():
                link(i, first.setdefault((field, r[field]), i))
        for key in MENTION.findall((r.get("notes") or {}).get("text", "")):
            if key in ids:
                link(i, ids[key])
        for run in windows(parsed[i], 10):
            link(i, first.setdefault(("run", run), i))
    return [root(i) for i in parent]


def query(lines):
    """One deterministic sample per record. No ranking by rarity or answer."""
    choices = [w for w in windows(lines, 5) if w[:2] != w[3:]]
    return choices[(len(choices) - 1) // 2] if choices else None


def build_index(pool):
    postings = defaultdict(set)
    flanks = defaultdict(lambda: defaultdict(set))
    for i, lines in pool.items():
        for pair in pairs([" ".join(line) for line in lines]):
            postings[pair].add(i)
        for w in windows(lines, 5):
            flanks[w[:2], w[3:]][i].add(w[2])
    return postings, flanks


def retrieve(index, left, right):
    postings, flanks = index
    bag = postings.get(left, set()) & postings.get(right, set())
    hits = flanks.get((left, right), {})
    if not hits.keys() <= bag:
        raise AssertionError("A flanking candidate lacks one of its pairs")
    return bag, hits


def record(counter, pool, alternative, intact_bag, intact_flanks, answer):
    bag, flanks = pool
    reverse_bag, reverse = alternative
    if bag != reverse_bag:
        raise AssertionError("Swapping pairs changed the bag")
    counter["n"] += 1
    for key, hits, base in (("pairs", bag, intact_bag), ("flanks", flanks, intact_flanks),
                            ("exchanged", reverse, None)):
        counter[key + "_any"] += bool(hits)
        counter[key + "_unique"] += len(hits) == 1
        counter[key + "_records"] += len(hits)
        if base is not None:
            counter[key + "_survivor"] += len(hits) == 1 and len(base) > 1
    counter["pairs_only"] += bool(bag and not flanks)
    counter["flanks_only"] += bool(flanks and not bag)
    if len(flanks) == 1:
        choices = next(iter(flanks.values()))
        verdict = "conflict" if len(choices) > 1 else "same" if answer in choices else "different"
        counter[verdict] += 1


def verify_matches(pool, left, right, bag, hits):
    """Slow cross-check using the original ranker and direct row scans."""
    candidates = {i: [" ".join(row) for row in lines] for i, lines in pool.items()}
    expected = rank([" ".join((*left, "?", *right))], candidates)
    if bag != {entry["id"] for entry in expected}:
        raise AssertionError("Postings disagree with match.rank")
    direct = defaultdict(set)
    for i, lines in pool.items():
        for row in lines:
            for k in range(2, len(row) - 2):
                if row[k-2:k] == left and row[k+1:k+3] == right and row[k] != "?":
                    direct[i].add(row[k])
    if direct != hits:
        raise AssertionError("Flank index disagrees with the direct scan")


def evaluate(pool, groups, verify=False):
    index = build_index(pool)
    seen = set()
    results = defaultdict(Counter)
    for i, lines in pool.items():
        w = query(lines)
        if not w:
            continue
        left, right = w[:2], w[3:]
        bag, hits = retrieve(index, left, right)
        rev_bag, rev = retrieve(index, right, left)
        if verify:
            verify_matches(pool, left, right, bag, hits)
            verify_matches(pool, right, left, rev_bag, rev)
        if i not in bag or w[2] not in hits[i]:
            raise AssertionError("Source positive control failed")
        for label, drop in (("present", set()), ("drop_source", {i}),
                            ("drop_group", groups[i]), ("one_per_group", groups[i])):
            if label == "one_per_group" and i in seen:
                continue
            forward = bag - drop, {j: c for j, c in hits.items() if j not in drop}
            reverse = rev_bag - drop, {j: c for j, c in rev.items() if j not in drop}
            record(results[label], forward, reverse, bag, hits, w[2])
        seen.update(groups[i])
    return results


def run(records, verify=False):
    counts = Counter()
    parsed = [parse(r, counts) for r in records]
    labels = components(records, parsed)
    blocked = {labels[i] for i, r in enumerate(records) if r["_id"] in EXPOSED}
    members = defaultdict(set)
    for i, g in enumerate(labels):
        members[g].add(i)
    groups = [members[label] for label in labels]
    pool = {i: lines for i, lines in enumerate(parsed)
            if labels[i] not in blocked and any(windows(lines, 2))}
    counts.update(records=len(records), components=len(members),
                  nonsingletons=sum(len(g) > 1 for g in members.values()),
                  exposed=sum(g in blocked for g in labels), references=len(pool))
    results = evaluate(pool, groups, verify)
    for summary in results.values():
        for category in ("same", "different", "conflict"):
            summary[category] += 0
    return {"coverage": counts, **results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("example", type=Path)
    parser.add_argument("--verify", action="store_true",
                        help="Repeat retrieval using match.rank and direct row scans")
    args = parser.parse_args()
    print(json.dumps(run(load(args.example), args.verify), indent=2, sort_keys=True))
