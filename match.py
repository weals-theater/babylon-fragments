"""Rank candidate passages by distinct shared pairs of visible sign tokens.

Input is normalized JSON, never raw ATF. A question mark marks missing or
withheld material. Use a queries array for a batch of single-line searches.
The built-in case uses invented identifiers exclusively.
"""
import argparse
import json
from pathlib import Path

from match_review import profile


def pairs(lines):
    """Record one-based line numbers without crossing damage or line breaks."""
    if not isinstance(lines, list) or not all(isinstance(x, str) for x in lines):
        raise ValueError("Each passage must be a list of strings")
    result = {}
    for number, line in enumerate(lines, 1):
        tokens = line.split()
        for a, b in zip(tokens, tokens[1:]):
            if "?" in (a, b):
                continue
            result.setdefault((a, b), set()).add(number)
    return result


def rank(query, candidates, minimum=2, *, review=True, candidate_rows=None):
    """Annotate weak top matches without removing or reordering results.

    Each candidate is a distinct row unless candidate_rows groups copies.
    Pass review=False for the original result schema.
    """
    if minimum < 1:
        raise ValueError("minimum must be positive")
    if candidate_rows is not None:
        if (not isinstance(candidate_rows, dict) or candidate_rows.keys() != candidates.keys()
                or any(type(row) not in (int, str) for row in candidate_rows.values())):
            raise ValueError("candidate_rows must map every candidate ID to a string or integer")
    # A one-pair rival can prevent exclusivity even when absent from output.
    cutoff = 1 if review and minimum <= 2 else minimum
    visible = pairs(query)
    results = []
    below = []
    for key, lines in candidates.items():
        target = pairs(lines)
        shared = sorted(visible.keys() & target.keys())
        if len(shared) < cutoff:
            continue
        evidence = [
            {"pair": list(pair), "query_lines": sorted(visible[pair]),
             "candidate_lines": sorted(target[pair])}
            for pair in shared
        ]
        target_list = results if len(shared) >= minimum else below
        target_list.append({"id": key, "score": len(shared), "evidence": evidence})
    results.sort(key=lambda item: (-item["score"], item["id"]))
    if review and results and results[0]["score"] == 2:
        check = profile(query, candidates, results + below, candidate_rows)
        _annotate(results, check)
    return results


def _annotate(hits, check):
    if check and check.flagged:
        for hit in hits:
            if hit["score"] == check.score:
                hit["review"] = check.annotation()


def _line(value):
    return isinstance(value, str) and (not value or value.splitlines() == [value])


def _window(value):
    return (isinstance(value, list) and len(value) == 2
            and all(line is None or _line(line) for line in value))


def _confirmed(left, right):
    """Both sides must match in order on this one qualifying reading."""
    return all(a and b and pairs([a]).keys() & pairs([b]).keys()
               for a, b in zip(left, right))


def _suggest(case, minimum, review):
    query, candidates = case.get("query"), case.get("candidates")
    rows = case.get("candidate_rows")
    left = case.get("query_neighbors", [None, None])
    windows = case.get("candidate_neighbors", {})
    if not isinstance(candidates, dict) or not all(isinstance(k, str) for k in candidates):
        raise ValueError("candidates must map string IDs to passages")
    if not all(isinstance(p, list) and len(p) == 1 and _line(p[0])
               for p in (query, *candidates.values())):
        raise ValueError("Each batch passage must contain exactly one line")
    if (not _window(left) or not isinstance(windows, dict)
            or not windows.keys() <= candidates.keys() or not all(map(_window, windows.values()))):
        raise ValueError("Use [previous, next] lines or nulls for known readings only")

    # Even with annotations off, a one-pair rival can prevent a suggestion.
    hits = rank(query, candidates, minimum=1, review=False, candidate_rows=rows)
    if not hits or hits[0]["score"] < minimum:
        return None
    check = profile(query, candidates, hits, rows)
    if not check or not check.supports:
        return None
    top = [h for h in hits if h["score"] == check.score]
    if review:
        _annotate(top, check)
    key = top[0]["id"]
    supporting = [s.key for s in check.supports
                  if s.key in windows and _confirmed(left, windows[s.key])]
    return dict(id=case["id"], work=case["work"], row=key if rows is None else rows[key],
                score=check.score, confirmed=bool(supporting), confirmed_by=supporting,
                readings=top)


def order_batch(suggestions, *, diversity=True):
    """Order all proposed locations before applying any review budget."""
    ranked = sorted(suggestions, key=lambda h: (not h["confirmed"], -h["score"],
                                                h["id"], h["work"]))
    if not diversity:
        return ranked
    seen = set()
    first, repeats, other = [], [], []
    for hit in ranked:
        if not hit["confirmed"]:
            other.append(hit)
            continue
        location = hit["work"], hit["row"]
        (repeats if location in seen else first).append(hit)
        seen.add(location)
    return first + repeats + other


def rank_batch(queries, minimum=2, *, review=True, diversity=True, limit=None):
    """Return at most one exclusive winning row per query and work.

    Use opaque query IDs and stable row IDs within each reference work.
    Supply only immediate neighbors from the same copy. Use None for gaps.
    The optional limit applies to the batch as a whole, after ordering.
    """
    if type(minimum) is not int or minimum < 2:
        raise ValueError("Batch searches require a minimum of at least two pairs")
    if limit is not None and (type(limit) is not int or limit < 1):
        raise ValueError("limit must be a positive integer")
    if isinstance(queries, (str, bytes, dict)) or not hasattr(queries, "__iter__"):
        raise ValueError("queries must be an iterable of search records")
    seen = set()
    suggestions = []
    for case in queries:
        if not isinstance(case, dict) or not all(
                isinstance(case.get(k), str) and case[k] for k in ("id", "work")):
            raise ValueError("Each batch query needs nonempty string id and work fields")
        key = case["id"], case["work"]
        if key in seen:
            raise ValueError("Duplicate query and work in batch")
        seen.add(key)
        hit = _suggest(case, minimum, review)
        if hit:
            suggestions.append(hit)
    return order_batch(suggestions, diversity=diversity)[:limit]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path, nargs="?",
                        default=Path(__file__).with_name("synthetic.json"))
    parser.add_argument("--minimum", type=int, default=2,
                        help="Minimum distinct pairs to retain (default 2)")
    parser.add_argument("--no-review", action="store_true",
                        help="Omit review annotations and keep the original JSON fields")
    parser.add_argument("--no-diversity", action="store_true",
                        help="Batch only. Keep confirmed repeats in score order")
    parser.add_argument("--limit", type=int,
                        help="Batch only. Show the first N suggestions across all works")
    args = parser.parse_args()
    if args.minimum <= 0:
        parser.error("--minimum must be positive")
    try:
        case = json.loads(args.case.read_text(encoding="utf-8"))
        if not isinstance(case, dict):
            raise ValueError("Expected a search object or an object with a queries array")
        if "queries" in case:
            if "query" in case or "candidates" in case:
                raise ValueError("Use either a single search or a queries array")
            if not isinstance(case["queries"], list):
                raise ValueError("queries must be an array")
            hits = rank_batch(case["queries"], args.minimum, review=not args.no_review,
                              diversity=not args.no_diversity, limit=args.limit)
        else:
            if args.no_diversity or args.limit is not None:
                raise ValueError("--no-diversity and --limit require a queries array")
            if "query" not in case or not isinstance(case.get("candidates"), dict):
                raise ValueError("A single search needs query and candidates")
            hits = rank(case["query"], case["candidates"], args.minimum,
                        review=not args.no_review, candidate_rows=case.get("candidate_rows"))
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(hits, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
