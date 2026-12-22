"""Audit one pinned eBL example locally. Print counts, never source lines."""
import argparse
from collections import Counter
from hashlib import sha1
import json
from pathlib import Path
import re

BLOB = "318d172babc654ac04866f2bdd4b75c6e618f466"
IDS = ("BM.128072", "K.10395")
BREAK = re.compile(r"\b(?:missing|broken)\b", re.I)
# One-based positions in the equal exported rows. See studies/corpus-audit/result.md.
EXCLUDE = ({1, 2}, {1, 2, 3}, {1}, {1, 3})
EXPANSION = (set(), {5, 6, 7, 8}, set(), set())


def load(path):
    data = Path(path).read_bytes()
    header = f"blob {len(data)}\0".encode()
    if sha1(header + data).hexdigest() != BLOB:
        raise ValueError("Wrong eBL example blob. Never reuse masks on another revision.")
    return json.loads(data)


def atf_rows(atf):
    """Return text candidates and flags before each row. Specific to this sample."""
    heading = gap = False
    for line in atf.splitlines():
        if line.startswith("@"):
            heading = True
        elif line.startswith("$"):
            gap |= bool(BREAK.search(line))
        elif line and not line.startswith(("#", "//")):
            yield line, heading, gap
            heading = gap = False


def pair_slots(keep):
    """Positions, not distinct n-grams. Never splice across a masked position."""
    return sum(a and b for a, b in zip(keep, keep[1:]))


def inspect(record):
    c = Counter(records=1)
    for key in ("atf", "signs"):
        c[f"missing_or_empty_{key}"] = int(not record.get(key))
    c["notes"] = int(bool((record.get("notes") or {}).get("text", "").strip()))
    c["joins_field"] = int("joins" in record)
    if not record.get("atf") or not record.get("signs"):
        c["excluded"] += 1
        return c
    atf, signs = record["atf"], record["signs"]
    lines = list(atf_rows(atf))
    code = [s.split() for s in signs.split("\n")]
    c["candidate_rows"] = len(lines)
    c["other_atf_rows"] = len(atf.splitlines()) - len(lines)
    c["parallel_metadata"] = sum(line.startswith("//") for line in atf.splitlines())
    c["empty_code_rows"] = code.count([])
    c["trailing_empty"] = int(signs.endswith("\n"))
    c["splitlines_mismatch"] = int(len(lines) != len(signs.splitlines()))
    c["row_mismatch"] = int(len(lines) != len(code))
    if c["row_mismatch"]:
        c["excluded"] += 1
        return c
    for line, _, _ in lines:
        body = line.partition(".")[2]
        for symbol, key in (("[", "bracket"), ("...", "ellipsis"),
                            ("?", "question"), ("#", "hash")):
            c[key] += int(symbol in body)
    for row in code:
        c["X_token"] += int("X" in row)
        c["unknown_code"] += int("?" in row)
    eligible = [pair_slots([s not in {"?", "X"} for s in row]) > 0 for row in code]
    for i in range(1, len(lines)):
        _, heading, gap = lines[i]
        c["neighbors"] += 1
        pairable = eligible[i - 1] and eligible[i]
        c["pairable"] += pairable
        for key, flag in (("heading", heading), ("gap", gap),
                          ("both", heading and gap), ("either", heading or gap)):
            c[key] += flag
            c["pairable_" + key] += flag and pairable
    return c


def compare_rows(left, right):
    """Audit only the four reviewed rows. The CLI checks the blob before use."""
    if left != right or list(map(len, left)) != [9, 8, 4, 3]:
        raise ValueError("The reviewed code-row alignment is absent")
    results = {}
    for method in ("raw", "mask_X", "screen", "strict"):
        slots = []
        complete = 0
        for i, row in enumerate(left):
            keep = [method == "raw" or c != "X" for c in row]
            if method in ("screen", "strict"):
                mask = EXCLUDE[i] | (EXPANSION[i] if method == "strict" else set())
                keep = [ok and j not in mask for j, ok in enumerate(keep, 1)]
            complete += all(keep)
            slots.append(pair_slots(keep))
        results[method] = dict(intact_rows=complete, pair_slots=slots, total=sum(slots))
    return results


def audit(records):
    index = {r["_id"]: r for r in records}
    if len(index) != len(records) or not all(index):
        raise ValueError("Record IDs must be unique and populated")
    summaries = [inspect(r) for r in records]
    keys = sorted(set().union(*(s.keys() for s in summaries)) | {"excluded"})
    counts = {key: [sum(s[key] for s in summaries), sum(s[key] > 0 for s in summaries)]
              for key in keys}
    ids = {}
    for key in ("cdliNumber", "bmIdNumber"):
        values = [r["externalNumbers"].get(key) for r in records]
        filled = list(filter(None, values))
        ids[key] = [len(filled), len(set(filled))]
    if any(inspect(index[k])["excluded"] for k in IDS):
        raise ValueError("Cannot align the two example records")
    a, b = ([s.split() for s in index[k]["signs"].split("\n")] for k in IDS)
    return {"counts_total_and_records": counts, "id_filled_and_unique": ids,
            "known_pair": compare_rows(a[2:6], b[11:15])}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fragments_json", type=Path)
    print(json.dumps(audit(load(parser.parse_args().fragments_json)), indent=2))
