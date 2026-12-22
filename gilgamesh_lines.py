"""BF-06. Verify two local snapshots and print aggregate diagnostics only."""
import argparse
from collections import Counter, defaultdict
from hashlib import sha256
import json
from pathlib import Path
import re

from match import pairs

EDITION = "3b5235454484f04f72989612f4c38529eae6837a7f6e480134c9b040d55eb727"
CONTROLS = "3dfcc07a396a0c35f89cc03fd3db8f00ced8b4c48dc1857e9a35e03965317211"


def read_snapshot(path, digest):
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError("Unexpected snapshot. Check the study plan.")
    return json.loads(data)


def plain(token):
    return (token.get("enclosureType") == [] and token.get("erasure") == "NONE"
            and token.get("value") == token.get("cleanValue")
            and not token.get("flags"))


def literal(word):
    """Entire word or one boundary. Never infer a reading from a clean value."""
    if (word["type"] != "Word" or not plain(word) or word["normalized"]
            or word["language"] != "AKKADIAN" or word["hasOmittedAlignment"]
            or word["hasVariantAlignment"]):
        return ["?"]
    parts = word["parts"]
    if not len(parts) % 2 or "".join(p["value"] for p in parts) != word["value"]:
        return ["?"]
    signs = []
    for i, p in enumerate(parts):
        if not plain(p):
            return ["?"]
        if i % 2:
            if p["type"] != "Joiner" or p["value"] not in {"-", "."}:
                return ["?"]
            continue
        if (p["type"] not in {"Reading", "Logogram"} or p["flags"] != []
                or p["modifiers"] or p.get("sign") or p.get("surrogate")
                or len(p["nameParts"]) != 1 or p["nameParts"][0]["type"] != "ValueToken"
                or not plain(p["nameParts"][0])
                or not re.fullmatch(r"[^\W\d_₀-₉]+[₀-₉]*", p["value"])):
            return ["?"]
        signs.append(p["value"])
    return signs


def features(tokens):
    return frozenset(pairs([" ".join(tokens)]))


def family(m):
    stem = re.fullmatch(r"(\d+)[a-z]?", m["siglumDisambiguator"])
    if not stem:
        raise ValueError("Unexpected manuscript siglum")
    return m["provenance"], m["period"], stem[1]


def prepare(edition, *, keep_tokens=False, skip_omitted=False):
    """BF-06 defaults to pair sets and stops on unhandled omissions.

    BF-09 needs sign positions and excludes whole readings with omissions.
    Both use the same two-distinct-pair eligibility rule.
    """
    witnesses = {m["id"]: family(m) for m in edition["manuscripts"]
                 if m["type"] == "Library"}
    readings = []
    stats = Counter(display_rows=len(edition["lines"]), witnesses=len(witnesses),
                    families=len(set(witnesses.values())))
    for row, line in enumerate(edition["lines"]):
        for variant in line["variants"]:
            for record in variant["manuscripts"]:
                identity = record["manuscriptId"]
                if identity not in witnesses:
                    stats["excluded_quotations"] += 1
                    continue
                if record["omittedWords"]:
                    if skip_omitted:
                        stats["excluded_omissions"] += 1
                        continue
                    raise ValueError("Recheck handling of omitted words")
                stats["library_readings"] += 1
                tokens = []
                for w in record["line"]["content"]:
                    part = literal(w)
                    if w["type"] == "Word":
                        stats["words" if part != ["?"] else "excluded_words"] += 1
                    else:
                        stats["other_boundaries"] += 1
                    tokens.extend(part)
                visible = features(tokens)
                if len(visible) >= 2:
                    readings.append((witnesses[identity], row,
                                     tuple(tokens) if keep_tokens else visible))
    stats["eligible"] = len(readings)
    stats["eligible_rows"] = len({row for _, row, _ in readings})
    return readings, stats


def wrong_works(edition, controls):
    exclude = {".".join(filter(None, (n["prefix"], n["number"], n["suffix"])))
               for n in (m["museumNumber"] for m in edition["manuscripts"])}
    retained = [p for p in controls["passages"]
                if not exclude.intersection((p["witness"], p["group"]))]
    pool = [features([s or "?" for s in line]) for p in retained for line in p["lines"]]
    return [f for f in pool if len(f) >= 2], dict(
        passages=len(retained), works=len({p["chapter"] for p in retained}),
        total_lines=len(pool))


def compare(query, candidates):
    """No IDs, row numbers, metadata or ground truth in the scorer."""
    return [len(query & candidate) for candidate in candidates]


def top_rows(rows, scores, minimum):
    best = max(scores, default=0)
    if best < minimum:
        return set()
    return {row for row, score in zip(rows, scores) if score == best}


def evaluate(readings, other, minimum):
    stats = Counter({k: 0 for k in (
        "n", "correct", "wrong", "tie", "tie_includes_target", "below",
        "absent_unique", "absent_tie", "absent_below", "correct_then_alert",
        "correct_then_abstain", "tie_then_alert", "wrong_then_alert", "other_any")})
    groups = defaultdict(Counter)
    covered = set()
    for group, target, query in readings:
        pool = [(r, f) for g, r, f in readings if g != group]
        if not any(r == target for r, _ in pool):
            continue
        covered.add(target)
        stats["n"] += 1
        groups[group]["n"] += 1
        winners = top_rows([r for r, _ in pool],
                           compare(query, [f for _, f in pool]), minimum)
        negative = [(r, f) for r, f in pool if r != target]
        absent = top_rows([r for r, _ in negative],
                          compare(query, [f for _, f in negative]), minimum)
        if winners == {target}:
            stats["correct"] += 1
            groups[group]["correct"] += 1
            stats["correct_then_alert" if len(absent) == 1
                  else "correct_then_abstain"] += 1
        elif len(winners) > 1:
            stats["tie"] += 1
            stats["tie_includes_target"] += int(target in winners)
        else:
            stats["wrong" if winners else "below"] += 1
        if len(absent) == 1:
            stats["absent_unique"] += 1
            if len(winners) > 1:
                stats["tie_then_alert"] += 1
            elif winners and winners != {target}:
                stats["wrong_then_alert"] += 1
        else:
            stats["absent_tie" if absent else "absent_below"] += 1
        if minimum == 2 and max(compare(query, other), default=0) >= minimum:
            stats["other_any"] += 1
    if minimum != 2:
        del stats["other_any"]
    stats["tested_rows"] = len(covered)
    stats["families_with_queries"] = len(groups)
    stats["correct_fraction_by_family"] = sorted(
        f"{g['correct']}/{g['n']}" for g in groups.values())
    return stats


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("edition", type=Path)
    parser.add_argument("controls", type=Path)
    args = parser.parse_args()
    edition = read_snapshot(args.edition, EDITION)
    readings, audit = prepare(edition)
    other, controls = wrong_works(edition, read_snapshot(args.controls, CONTROLS))
    controls["eligible_lines"] = len(other)
    controls["distinct_pair_sets"] = len(set(other))
    print(json.dumps({"audit": audit, "controls": controls,
                      "minimum_2": evaluate(readings, other, 2),
                      "minimum_3": evaluate(readings, other, 3)}, indent=2))


if __name__ == "__main__":
    main()
