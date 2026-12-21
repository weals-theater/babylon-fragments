"""Rank candidate passages by distinct shared pairs of visible sign tokens.

Input is normalized JSON, never raw ATF. A question mark marks missing or
withheld material. The built-in case uses invented identifiers exclusively.
"""
import argparse
import json
from pathlib import Path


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


def rank(query, candidates, minimum=2):
    """Return accepted candidate IDs and line evidence, highest overlap first."""
    if minimum < 1:
        raise ValueError("minimum must be positive")
    visible = pairs(query)
    results = []
    for key, lines in candidates.items():
        target = pairs(lines)
        shared = sorted(visible.keys() & target.keys())
        if len(shared) < minimum:
            continue
        evidence = [
            {"pair": list(pair), "query_lines": sorted(visible[pair]),
             "candidate_lines": sorted(target[pair])}
            for pair in shared
        ]
        results.append({"id": key, "score": len(shared), "evidence": evidence})
    return sorted(results, key=lambda item: (-item["score"], item["id"]))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", type=Path, nargs="?",
                        default=Path(__file__).with_name("synthetic.json"))
    parser.add_argument("--minimum", type=int, default=2,
                        help="Minimum distinct pairs to retain (default 2)")
    args = parser.parse_args()
    if args.minimum <= 0:
        parser.error("--minimum must be positive")
    case = json.loads(args.case.read_text(encoding="utf-8"))
    hits = rank(case["query"], case["candidates"], args.minimum)
    print(json.dumps(hits, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
