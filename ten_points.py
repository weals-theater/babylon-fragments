"""BF-35. Test ten points at full review budgets and earlier stopping points."""
import argparse
import json
from pathlib import Path

from nine_points import BF34, unchanged
from six_points import GapStudy, evaluate

BF35 = GapStudy((*BF34.limits, "ten"), track_order=True)


def check_nine(report, expected):
    """Check the fixed and alternate BF-34 results before reporting Ten."""
    for arm, counts in expected.items():
        fixed = report["fixed"][arm]["nine"]
        ties = report["ties"][arm]["pooled"]["nine"]
        if (fixed["rows"], fixed["correct"], ties["declines"]) != counts:
            raise ValueError(f"BF-34 {arm} results changed")
    for arm in ("missing_row", "missing_work"):
        if any(report["fixed"][arm][rule]["correct"] for rule in BF35.limits):
            raise ValueError(f"Unexpected correct call in {arm}")


def predictions(new, related, development):
    """Evaluate membership, an earlier gain and exact agreement separately."""
    panels = (new, related, development)
    membership = all(unchanged(panel, comparison, "swaps")
                     for panel in panels for comparison in ("vs_nine", "vs_default"))
    primary = new["fixed"]["present"]
    early = primary["vs_nine"]
    exact = all(unchanged(panel, "vs_default", "moved") for panel in panels)
    return dict(membership_prediction=membership,
                early_gain_prediction=early["row_wins"] > 0 and early["call_losses"] == 0,
                shorter_lists_behind_default=primary["vs_default"]["row_losses"],
                matches_default_order=exact)


def run(folder):
    new, related, development = evaluate(folder, BF35)
    check_nine(new, dict(present=(85, 122, 25), mixed=(80, 102, 96), global_twenty=(20, 20, 0)))
    check_nine(related, dict(present=(32, 46, 0), mixed=(32, 40, 0), global_twenty=(20, 20, 0)))
    check_nine(development, dict(present=(109, 151, 0), mixed=(113, 134, 0), global_twenty=(20, 20, 0)))
    return dict(**predictions(new, related, development),
                new=new, related=related, development=development)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with BF-24 and BF-23 displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
