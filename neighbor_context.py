"""BF-19. Test immediate numbered neighbors of fixed single-line suggestions."""
import argparse
from collections import Counter
from dataclasses import dataclass
import json
from pathlib import Path

import match
from match_review import profile
from pair_support import DIGESTS, check_split
from tablet_readings import features, literal, read_snapshot
from withdrawal_across_works import INPUTS, provenance, screen
from xi_split import collect, spans

LABELS = {"o", "r", "i", "ii", "iii", "iv", "v", "vi"}
FIELDS = ("correct", "wrong", "missing_row", "induced", "missing_work")
RULES = ("ordered", "one_pair", "reversed")


def numbered(edition):
    """Locate neighbors by manuscript numbers alone. Reserve even excluded slots."""
    occupied = Counter()
    disabled = set()
    plain = {}
    for row, line in enumerate(edition["lines"]):
        for v, variant in enumerate(line["variants"]):
            for i, record in enumerate(variant["manuscripts"]):
                labels = record["labels"]
                if len(labels) != 1 or labels[0] not in LABELS:
                    continue
                section = record["manuscriptId"], labels[0]
                number = record["line"].get("lineNumber", {})
                kind = number.get("type")
                if kind == "LineNumberRange":
                    a, b = number["start"], number["end"]
                    if a["hasPrime"] != b["hasPrime"] or a["number"] > b["number"]:
                        disabled.add(section)
                    else:
                        for n in range(a["number"], b["number"] + 1):
                            occupied[section, a["hasPrime"], n] += 1
                    continue
                if kind != "LineNumber":
                    disabled.add(section)
                    continue
                slot = section, number["hasPrime"], number["number"]
                occupied[slot] += 1
                key = row, v, i
                if (number["number"] > 0
                        and number["prefixModifier"] is None and number["suffixModifier"] is None
                        and all(note["type"] == "NoteLine" for note in record["paratext"])):
                    plain[slot] = key

    unique = {slot: key for slot, key in plain.items()
              if occupied[slot] == 1 and slot[0] not in disabled}
    links = {}
    for (section, prime, n), key in unique.items():
        links[key] = (unique.get((section, prime, n - 1)), unique.get((section, prime, n + 1)))
    return links


def neighbors(edition, readings):
    links = numbered(edition)
    eligible = {r.key for r in readings if not r.spanning}
    result = {r.key: (None, None) for r in readings}
    for key in eligible & links.keys():
        result[key] = tuple(k if k in eligible else None for k in links[key])
    return result


def lengths(edition, keys):
    """Audit short XII neighbors after scoring. Never expose pair identities."""
    links = numbered(edition)

    def size(key):
        if key is None:
            return None
        row, v, i = key
        record = edition["lines"][row]["variants"][v]["manuscripts"][i]
        items = record["line"]["content"]
        if record["omittedWords"] or spans(items):
            return None
        return len(features(tuple(s for item in items for s in literal(item))))

    return [[size(k) for k in links.get(key, (None, None))] for key in keys]


def window(reading, links, available):
    """Never fetch a neighbor outside the current pool or step past a hole."""
    return tuple(features(available[k].tokens) if k in available else None
                 for k in links[reading.key])


def compare(left, right):
    return tuple(len(a & b) if a is not None and b is not None else None
                 for a, b in zip(left, right))


def verdict(scores, minimum=2):
    """Do not pool weak evidence across directions or copies."""
    if any(n is not None and n >= minimum for pair in scores for n in pair):
        return "supported"
    if not scores or (None, None) in scores:
        return "unknown"
    return "rejected"


@dataclass(frozen=True)
class Search:
    score: int
    top: tuple
    qualified: tuple
    exclusive: frozenset
    windows: tuple


def search(tokens, pool, links):
    """Hold the BF-18 winners fixed. Fetch only their searchable neighbors."""
    query = [" ".join(tokens)]
    candidates = {i: [" ".join(r.tokens)] for i, r in enumerate(pool)}
    rows = {i: r.row for i, r in enumerate(pool)}
    hits = match.rank(query, candidates, minimum=1, review=False)
    check = profile(query, candidates, hits, rows)
    score = hits[0]["score"] if hits else 0
    top = tuple(pool[h["id"]] for h in hits if h["score"] == score)
    supports = check.supports if check else ()
    qualified = tuple(pool[s.key] for s in supports)
    exclusive = frozenset().union(*(s.exclusive for s in supports))
    available = {r.key: r for r in pool}
    windows = tuple(window(r, links, available) for r in qualified)
    return Search(score, top, qualified, exclusive, windows)


def decisions(query, windows):
    ordered = [compare(query, w) for w in windows]
    reverse = [compare(query, w[::-1]) for w in windows]
    return dict(ordered=verdict(ordered), one_pair=verdict(ordered, 1),
                reversed=verdict(reverse))


def describe(query, missing, present, target, pool, links):
    """Compare all top readings on each restored row, including nonexclusive copies."""
    wrong = missing.qualified[0].row
    if {r.row for r in present.top} != {target, wrong} or present.score != missing.score:
        raise ValueError("BF-18 restored tie changed")
    available = {r.key: r for r in pool}

    def detail(windows):
        shared = [compare(query, w) for w in windows]
        return dict(candidate_pairs=[[len(s) if s is not None else None for s in w]
                                     for w in windows],
                    shared=shared, decision=verdict(shared))

    def restored(row):
        return detail([window(r, links, available) for r in present.top if r.row == row])

    answer, rival = restored(target), restored(wrong)
    sides = answer["decision"], rival["decision"]
    resolved = "unresolved"
    if set(sides) == {"supported", "rejected"}:
        resolved = "answer" if sides[0] == "supported" else "rival"
    return dict(score=missing.score, query_pairs=[len(s) if s is not None else None for s in query],
                missing=detail(missing.windows), restored_rival=rival,
                restored_answer=answer, tie=resolved)


def empty_counts():
    return {rule: {field: Counter(supported=0, rejected=0, unknown=0) for field in FIELDS}
            for rule in RULES}


def evaluate(readings, links, controls, control_links, *, audit=None):
    counts = empty_counts()
    cases = []
    all_readings = {r.key: r for r in readings}
    queries = []
    for q in readings:
        pool = [r for r in readings if r.family != q.family]
        removed = [r for r in pool if r.row == q.row]
        if not removed:
            continue
        queries.append(q)
        query = window(q, links, all_readings)
        present = search(q.tokens, pool, links)
        missing = search(q.tokens, [r for r in pool if r.row != q.row], links)
        other = search(q.tokens, controls, control_links)

        # Only the evaluator uses the removed text to label an induced alert.
        restored = set().union(*(features(r.tokens) for r in removed))
        induced = bool(missing.exclusive) and missing.exclusive <= restored
        correct = bool(present.qualified) and present.qualified[0].row == q.row
        for field, result in (("correct" if correct else "wrong", present),
                              ("missing_row", missing), ("missing_work", other)):
            if not result.qualified:
                continue
            for rule, status in decisions(query, result.windows).items():
                counts[rule][field][status] += 1
                if field == "missing_row" and induced:
                    counts[rule]["induced"][status] += 1
        if audit is not None and induced:
            case = describe(query, missing, present, q.row, pool, links)
            # Inspect lengths only in the restored edition, after all decisions.
            tied = sorted(present.top, key=lambda r: r.row != q.row)
            case["before_screen"] = lengths(audit, [q.key] + [r.key for r in tied])
            cases.append(case)

    return dict(eligible=len(readings), queries=len(queries), rows=len({q.row for q in queries}),
                with_neighbor=sum(any(links[q.key]) for q in queries), counts=counts,
                cases=sorted(cases, key=lambda c: c["score"]))


def summarize(results):
    pooled = empty_counts()
    for result in results:
        for rule in RULES:
            for field in FIELDS:
                pooled[rule][field].update(result["counts"][rule][field])
    totals = {k: sum(r[k] for r in results) for k in ("eligible", "queries", "rows", "with_neighbor")}
    return dict(**totals, counts=pooled)


def checkpoint(result, expected):
    totals = result["eligible"], result["queries"], result["rows"]
    for variant in result["counts"].values():
        if totals + tuple(sum(variant[k].values()) for k in FIELDS) != expected:
            raise ValueError("BF-17 baseline changed")


def run(folder):
    registry = json.loads(INPUTS.read_text(encoding="utf-8"))
    if set(registry) & {"XI", "XII"} or "ishtar" not in registry or len(registry) != 9:
        raise ValueError("BF-15 panel changed")
    witnesses, panels = [], {}
    for name, meta in {**registry, "XI": {}, "XII": {}}.items():
        digest = DIGESTS[name] if name in DIGESTS else meta["sha256"]
        edition = read_snapshot(folder / (name + ".json"), digest)
        witnesses.append(dict(manuscripts=edition["manuscripts"]))
        readings, _ = screen(edition, meta.get("exclude_library_ids", ()))
        panels[name] = readings, neighbors(edition, readings)
        if name == "ishtar":
            # The earlier control kept spanning centers. They cannot supply context.
            refs, _ = collect(edition, group=provenance)
            if len(refs) != 219:
                raise ValueError("BF-09 control changed")
            control = refs, neighbors(edition, refs)
        if name == "XII":
            audit = edition
        del edition
    check_split(witnesses)

    xii = evaluate(*panels["XII"], *control, audit=audit)
    checkpoint(xii, (137, 37, 18, 5, 7, 9, 2, 1))
    xi = evaluate(*panels["XI"], *control)
    checkpoint(xi, (506, 106, 42, 54, 5, 12, 5, 14))
    works = {name: evaluate(*panels[name], *panels["XI"]) for name in registry}
    pooled = summarize(works.values())
    checkpoint(pooled, (2607, 1884, 630, 905, 91, 327, 191, 121))
    primary = xii["counts"]["ordered"]
    return dict(prediction_met=primary["induced"]["rejected"] == 2
                and primary["correct"]["rejected"] <= 1,
                XII=xii, XI=xi, pooled=pooled, works=works)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with BF-15 displays and XII.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
