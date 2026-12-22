"""BF-15. Check for deletion-induced exclusive pairs in nine other works."""
import argparse
from collections import Counter
from fractions import Fraction
import json
from pathlib import Path

import exclusivity_withdrawal as bf13
from pair_support import DIGESTS, check_split
from tablet_readings import read_snapshot
from xi_split import collect

INPUTS = Path(__file__).parent / "studies" / "withdrawal-across-works" / "inputs.json"


def provenance(manuscript):
    """Keep the entire editorial group together, even with nonnumeric sigla."""
    if not manuscript["provenance"]:
        raise ValueError("Missing provenance")
    return (manuscript["provenance"],)


def screen(edition, exclude=()):
    library = [m["id"] for m in edition["manuscripts"] if m["type"] == "Library"]
    if len(set(library)) != len(library) or not set(exclude) <= set(library):
        raise ValueError("Check Library identifiers and exclusions")
    data, counts = collect(edition, group=provenance, exclude=exclude)
    strict = [r for r in data if not r.spanning]
    # Count each record at the first exclusion only.
    removed = dict(non_library=counts["non_library"], excluded_witness=counts["excluded_witness"],
                   omissions=counts["omissions"], short=counts["short_including_empty"],
                   spanning=len(data) - len(strict))
    return strict, dict(library_witnesses=len(library), removed=removed,
                        records=sum(removed.values()) + len(strict), eligible=len(strict))


def ratio(gains, denominator):
    return str(Fraction(gains, denominator)) if denominator else None


def study(readings, controls):
    result = bf13.evaluate(readings, controls)
    row, other = result["missing_row"], result["missing_work"]
    if (row["updated"] != row["frozen"] + row["gained"] or
            other["queries"] != row["queries"] or other["gained"] or
            other["updated"] != other["frozen"]):
        raise ValueError("Withdrawal or missing-work invariant failed")
    result["no_counterpart"] = len(readings) - row["queries"]
    result["gain_per_alert"] = ratio(row["gained"], row["alerts"])
    result["gain_per_retained"] = ratio(row["gained"], row["updated"])
    return result


def summarize(works):
    """A result on ten readings of one work still counts as one work."""
    rows, control = bf13.empty_counts(), bf13.empty_counts()
    totals = Counter()
    expected = Fraction()
    informative = positive = multiple = 0
    for work in works.values():
        row = work["missing_row"]
        rows.update(row)
        control.update(work["missing_work"])
        for field in ("query_rows", "affected_rows", "productive_deletions", "possible_deletions"):
            totals[field] += work[field]
        expected += Fraction(work["expected_gains"])
        informative += row["alerts"] > 0
        positive += row["gained"] > 0
        multiple += work["affected_rows"] >= 2
    return dict(works=len(works), with_alerts=informative, with_gains=positive,
                with_multiple_affected_rows=multiple, pooled=rows, control=control,
                expected_gains=str(expected), **totals)


def load_panel(folder):
    """Verify the anchor and prepare the same strict panel for paired studies."""
    anchor = bf13.run(folder)
    if (anchor["missing_row"]["frozen"], anchor["missing_row"]["gained"],
        anchor["affected_rows"], anchor["expected_gains"]) != (7, 5, 5, "190796/4434705"):
        raise ValueError("BF-13 withdrawal result changed")

    xi = read_snapshot(folder / "XI.json", DIGESTS["XI"])
    refs, _ = screen(xi)
    controls = [(r.row, r.tokens) for r in refs]
    panel = json.loads(INPUTS.read_text(encoding="utf-8"))
    # Check all witnesses before ranking without keeping ten editions in memory.
    witnesses = [dict(manuscripts=xi["manuscripts"])]
    del xi
    prepared = {}
    for name, meta in panel.items():
        edition = read_snapshot(folder / (name + ".json"), meta["sha256"])
        witnesses.append(dict(manuscripts=edition["manuscripts"]))
        prepared[name] = screen(edition, meta["exclude_library_ids"])
        del edition
    check_split(witnesses)
    return prepared, controls


def run(folder):
    prepared, controls = load_panel(folder)
    works = {key: dict(screen=audit, **study(data, controls))
             for key, (data, audit) in prepared.items()}
    return dict(control_readings=len(controls), summary=summarize(works), works=works)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with the nine displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), ensure_ascii=False, indent=2))
