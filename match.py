"""Rank candidate passages by distinct shared pairs of visible sign tokens.

Input is normalized JSON, never raw ATF. A question mark marks missing or
withheld material. The built-in case uses invented identifiers exclusively.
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
        if check and check.flagged:
            for hit in results:
                if hit["score"] == check.score:
                    hit["review"] = check.annotation()
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path, nargs="?",
                        default=Path(__file__).with_name("synthetic.json"))
    parser.add_argument("--minimum", type=int, default=2,
                        help="Minimum distinct pairs to retain (default 2)")
    parser.add_argument("--no-review", action="store_true",
                        help="Omit review annotations and keep the original JSON fields")
    args = parser.parse_args()
    if args.minimum <= 0:
        parser.error("--minimum must be positive")
    case = json.loads(args.case.read_text(encoding="utf-8"))
    try:
        hits = rank(case["query"], case["candidates"], args.minimum,
                    review=not args.no_review, candidate_rows=case.get("candidate_rows"))
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(hits, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
