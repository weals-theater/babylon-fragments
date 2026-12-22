"""Read pinned editions for the family and provenance studies.

The literal-word screen and family definition follow BF-06 at a7e8ae7.
Keep sign positions available for the BF-09 and BF-10 comparisons.
"""
from collections import Counter
from hashlib import sha256
import json
import re

from match import pairs

EDITION = "3b5235454484f04f72989612f4c38529eae6837a7f6e480134c9b040d55eb727"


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
