"""BF-01 passage scores. Inputs are pair-to-line maps from match.pairs."""
from collections import Counter
from math import fsum, log


def rarity(references):
    """Count a pair once per reference, even if the same line recurs."""
    counts = Counter(pair for doc in references for pair in doc)
    return {pair: log((len(references) + 1) / (count + 1))
            for pair, count in counts.items()}


def scores(query, reference, weights):
    """Return scores and line evidence, including a maximizing alignment."""
    shared = sorted(query.keys() & reference.keys())
    evidence = [(p, sorted(query[p]), sorted(reference[p])) for p in shared]
    aligned = {}
    for pair, qlines, rlines in evidence:
        for q in qlines:
            for r in rlines:
                aligned.setdefault((q, r), []).append(pair)

    # A position must advance by one in both passages, even across blank lines.
    options = (
        (weights[a] + weights[b], (q, r, a, b))
        for (q, r), first in aligned.items()
        for a in first for b in aligned.get((q + 1, r + 1), ())
        if a != b
    )
    best, alignment = max(options, default=(0, None))
    return {
        "count": len(shared),
        "rarity": round(fsum(weights[p] for p in shared), 12),
        "ordered": round(best, 12),
        "shared": evidence,
        "alignment": alignment,
    }
