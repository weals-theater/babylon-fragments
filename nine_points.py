"""BF-34. Test the nine-point limit at full and shorter review budgets."""
import argparse
import json
from pathlib import Path

from eight_points import BF33
from six_points import GapStudy, evaluate

BF34 = GapStudy((*BF33.limits, "nine"), track_order=True)


def check_eight(report, expected):
    """Verify the BF-33 baseline for fixed lists, alternative ties and controls."""
    for arm, counts in expected.items():
        fixed = report["fixed"][arm]["eight"]
        ties = report["ties"][arm]["pooled"]["eight"]
        if (fixed["rows"], fixed["correct"], ties["declines"]) != counts:
            raise ValueError(f"BF-33 {arm} results changed")
    for arm in ("missing_row", "missing_work"):
        if any(report["fixed"][arm][rule]["correct"] for rule in BF34.limits):
            raise ValueError(f"Unexpected correct call in {arm}")


def unchanged(panel, comparison, field):
    """Swaps and changed positions are nonnegative, even when summed across works."""
    fixed = all(row[comparison][field] == 0 for row in panel["fixed"].values())
    # The second endpoint is the maximum over the 100 paired orders.
    return fixed and all(t["pooled"][comparison][field][1] == 0 for t in panel["ties"].values())


def predictions(new, related, development):
    panels = (new, related, development)
    membership = all(unchanged(panel, comparison, "swaps")
                     for panel in panels for comparison in ("vs_eight", "vs_default"))
    shorter = new["fixed"]["present"]["vs_eight"]
    early_gain = shorter["row_wins"] > 0 and shorter["call_losses"] == 0
    exact = all(unchanged(panel, "vs_default", "moved") for panel in panels)
    return dict(membership_prediction=membership, early_gain_prediction=early_gain,
                matches_default_order=exact)


def run(folder):
    new, related, development = evaluate(folder, BF34)
    check_eight(new, dict(present=(85, 122, 25), mixed=(80, 102, 96), global_twenty=(20, 20, 0)))
    check_eight(related, dict(present=(32, 46, 0), mixed=(32, 40, 0), global_twenty=(20, 20, 0)))
    check_eight(development, dict(present=(109, 151, 0), mixed=(113, 134, 0), global_twenty=(20, 20, 0)))
    return dict(**predictions(new, related, development),
                new=new, related=related, development=development)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with BF-24 and BF-23 displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
