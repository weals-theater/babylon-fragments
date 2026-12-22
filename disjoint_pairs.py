"""Check whether two shared pairs rely on overlapping signs in Tablet XI."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import re
from typing import NamedTuple

import match


SNAPSHOT = "e518fae2b45e8133ea44129ee48592c07febee5125e7645280e297b6bcf13924"


class Reading(NamedTuple):
    group: str
    row: int
    text: str


def read_snapshot(path):
    data = path.read_bytes()
    if sha256(data).hexdigest() != SNAPSHOT:
        raise ValueError("Expected the pinned Standard Babylonian XI snapshot")
    return json.loads(data)


def plain(item):
    return (item["enclosureType"] == [] and item["erasure"] == "NONE"
            and item["value"] == item["cleanValue"] and not item.get("flags"))


def visible_word(word):
    """One intact word or one boundary. Never substitute editorial clean text."""
    if (word["type"] != "Word" or not plain(word) or word["normalized"]
            or word["language"] != "AKKADIAN" or word["hasOmittedAlignment"]
            or word["hasVariantAlignment"]):
        return "?"
    parts = word["parts"]
    if len(parts) % 2 == 0 or "".join(p["value"] for p in parts) != word["value"]:
        return "?"
    signs = []
    for i, part in enumerate(parts):
        if not plain(part):
            return "?"
        if i % 2:
            if part["type"] != "Joiner" or part["value"] not in {"-", "."}:
                return "?"
        elif (part["type"] in {"Reading", "Logogram"} and not part["modifiers"]
              and not part.get("sign") and not part.get("surrogate")
              and len(part["nameParts"]) == 1
              and part["nameParts"][0]["type"] == "ValueToken"
              and plain(part["nameParts"][0])
              and re.fullmatch(r"[^\W\d_₀-₉]+[₀-₉]*", part["value"])):
            signs.append(part["value"])
        else:
            return "?"
    return " ".join(signs)


def spans_lines(items):
    return any(t["type"] in {"LineBreak", "Column"}
               or any(p["type"] == "InWordNewline" for p in t.get("parts", []))
               for t in items)


def screen(record, audit):
    """Reject ambiguous line structure before extracting a single reading."""
    items = record["line"]["content"]
    if record["omittedWords"]:
        audit["omissions"] += 1
        return None
    if spans_lines(items):
        audit["spanning"] += 1
        return None
    if not items:
        audit["empty"] += 1
        return None

    tokens = []
    for item in items:
        value = visible_word(item)
        if item["type"] != "Word":
            audit["nonword_boundaries"] += 1
        elif value == "?":
            audit["excluded_words"] += 1
        else:
            audit["kept_words"] += 1
        tokens.append(value)
    text = " ".join(tokens)
    if len(match.pairs([text])) < 2:
        audit["too_few_pairs"] += 1
        return None
    return text


def prepare(edition):
    manuscripts = [m for m in edition["manuscripts"] if m["type"] == "Library"]
    groups = {m["id"]: m["provenance"] for m in manuscripts}
    numbers = {tuple(sorted(m["museumNumber"].items())) for m in manuscripts}
    if len(groups) != len(manuscripts) or len(numbers) != len(manuscripts):
        raise ValueError("Check duplicated witnesses before splitting")
    audit = Counter(rows=len(edition["lines"]), witnesses=len(groups),
                    provenances=len(set(groups.values())))
    readings = []
    for row, line in enumerate(edition["lines"]):
        for variant in line["variants"]:
            for record in variant["manuscripts"]:
                witness = record["manuscriptId"]
                if witness not in groups:
                    audit["non_library"] += 1
                    continue
                text = screen(record, audit)
                if text is not None:
                    readings.append(Reading(groups[witness], row, text))
    audit["eligible"] = len(readings)
    audit["eligible_rows"] = len({r.row for r in readings})
    return readings, audit


def disjoint_options(text):
    """All unordered choices of two distinct pair types on four positions."""
    signs = text.split()
    starts = [(i, pair) for i, pair in enumerate(zip(signs, signs[1:]))
              if "?" not in pair]
    return {frozenset((a, b)) for (i, a), (j, b) in combinations(starts, 2)
            if j - i >= 2 and a != b}


def triplets(text):
    signs = text.split()
    return {run for run in zip(signs, signs[1:], signs[2:])
            if "?" not in run and run[:2] != run[1:]}


def shape(text, evidence):
    """One-based positions in screened input, including boundary slots."""
    tokens = text.split()
    shared = {tuple(e["pair"]) for e in evidence}
    starts = [i for i, p in enumerate(zip(tokens, tokens[1:]), 1) if p in shared]
    return dict(distinct_pairs=len(match.pairs([text])), shared_starts=starts,
                boundaries=[i for i, t in enumerate(tokens, 1) if t == "?"])


def describe(query, winners, pool, arm):
    """Report the structure of the first veto without revealing readings."""
    hit = winners[0]
    candidate = pool[hit["id"]]
    shared = triplets(query.text) & triplets(candidate.text)
    carrying = {r.row for r in pool if (arm == "present" or r.row != query.row)
                and shared & triplets(r.text)}
    return dict(arm=arm, score=hit["score"], winning_readings=len(winners),
                query=shape(query.text, hit["evidence"]),
                candidate=shape(candidate.text, hit["evidence"]),
                shared_triplets=len(shared), outside_rows_with_triplet=len(carrying))


def decisions(query, pool, hits):
    """Apply both vetoes after ranking. Never break a tie or promote another row."""
    if not hits:
        return ("below",) * 3, []
    best = hits[0]["score"]
    winners = [hit for hit in hits if hit["score"] == best]
    rows = {pool[h["id"]].row for h in winners}
    if len(rows) > 1:
        return ("tie", "tie", "tie" if best >= 3 else "below"), winners
    outcome = "correct" if query.row in rows else "wrong"
    options = disjoint_options(query.text)
    supported = any(options & disjoint_options(pool[h["id"]].text) for h in winners)
    return (outcome, outcome if supported else "veto",
            outcome if best >= 3 else "below"), winners


def evaluate(readings):
    counts = defaultdict(Counter)
    groups = defaultdict(Counter)
    examples = {}
    tested_rows = set()
    for query in readings:
        pool = [r for r in readings if r.group != query.group]
        if not any(r.row == query.row for r in pool):
            continue
        tested_rows.add(query.row)
        group = groups[query.group]
        group["queries"] += 1
        # Only opaque indices and normalized lines enter match.py.
        hits = match.rank([query.text], {i: [r.text] for i, r in enumerate(pool)}, minimum=2)
        # Scores are per reading, so removing every target hit is exact.
        absent = [h for h in hits if pool[h["id"]].row != query.row]
        for arm, ranked in (("present", hits), ("absent", absent)):
            results, winners = decisions(query, pool, ranked)
            for rule, result in zip(("baseline", "disjoint", "minimum_3"), results):
                counts[arm + "_" + rule][result] += 1
            baseline, disjoint, _ = results
            if baseline in {"correct", "wrong"}:
                group[arm + "_" + baseline] += 1
                if disjoint == "veto":
                    group[arm + "_lost_" + baseline] += 1
                    if baseline == "wrong" and arm not in examples:
                        examples[arm] = describe(query, winners, pool, arm)
    return dict(tested_rows=len(tested_rows), counts=counts, groups=groups,
                first_wrong_veto=examples.get("present", examples.get("absent")))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edition", type=Path)
    args = parser.parse_args()
    readings, audit = prepare(read_snapshot(args.edition))
    print(json.dumps(dict(audit=audit, **evaluate(readings)), indent=2))


if __name__ == "__main__":
    main()
