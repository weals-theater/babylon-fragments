"""BF-33. Test the eight-point limit at the review cutoff and inside the list."""
import argparse
import json
from pathlib import Path

from seven_points import BF32
from six_points import GapStudy, evaluate

BF33 = GapStudy((*BF32.limits, "eight"), track_order=True)


def check_seven(report, expected):
    """Reject changes to the seven-point baseline before reporting new results."""
    for arm, counts in expected.items():
        fixed = report["fixed"][arm]["seven"]
        ties = report["ties"][arm]["pooled"]["seven"]
        if (fixed["rows"], fixed["correct"], ties["declines"]) != counts:
            raise ValueError(f"BF-32 {arm} results changed")
    for arm in ("missing_row", "missing_work"):
        fixed = report["fixed"][arm]
        if any(fixed[rule]["correct"] for rule in BF33.limits):
            raise ValueError(f"Unexpected correct call in {arm}")


def same_membership(report):
    """Swaps count outgoing IDs and cannot cancel when summed across works."""
    for comparison in ("vs_seven", "vs_default"):
        if any(x[comparison]["swaps"] for x in report["fixed"].values()):
            return False
        if any(x["pooled"][comparison]["identical"] != 100 for x in report["ties"].values()):
            return False
    return True


def run(folder):
    new, related, development = evaluate(folder, BF33)
    check_seven(new, dict(present=(85, 122, 25), mixed=(80, 102, 96), global_twenty=(20, 20, 0)))
    check_seven(related, dict(present=(32, 46, 0), mixed=(32, 40, 0), global_twenty=(20, 20, 0)))
    check_seven(development, dict(present=(109, 151, 0), mixed=(113, 134, 0), global_twenty=(20, 20, 0)))
    same = all(same_membership(panel) for panel in (new, related, development))
    moved = new["fixed"]["present"]["vs_seven"]["moved"]
    return dict(membership_prediction=same, order_prediction=moved > 0,
                new=new, related=related, development=development)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with BF-24 and BF-23 displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
