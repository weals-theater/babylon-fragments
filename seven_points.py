"""BF-32. Count distinct lines and correct matches at a seven-point gap."""
import argparse
import json
from pathlib import Path

from six_points import BF31, GapStudy, evaluate

BF32 = GapStudy((*BF31.limits, "seven"))


def check_six(report, expected):
    """Verify BF-31 coverage, correct calls and loss counts on the same queues."""
    for arm, (rows, correct, declines) in expected.items():
        fixed = report["fixed"][arm]["six"]
        ties = report["ties"][arm]["pooled"]["six"]
        if (fixed["rows"], fixed["correct"], ties["declines"]) != (rows, correct, declines):
            raise ValueError(f"BF-31 {arm} results changed")
    for arm in ("missing_row", "missing_work"):
        fixed = report["fixed"][arm]
        if any(fixed[rule]["correct"] for rule in BF32.limits):
            raise ValueError(f"Unexpected correct call in {arm}")


def predictions(primary):
    """Require actual retention of the Six lines and the full set of Default gains."""
    present = primary["fixed"]["present"]
    mixed = primary["fixed"]["mixed"]
    ties = primary["ties"]["mixed"]["pooled"]
    seven = present["seven"]
    coverage = (seven["retained"] == present["default"]["gained"]
                and present["vs_six"]["lost"] == 0
                and seven["rows"] > present["six"]["rows"]
                and seven["correct"] >= present["six"]["correct"])
    no_extra_loss = mixed["vs_six"]["net_loss"] <= 0 and ties["vs_six"]["declines"] == 0
    return dict(present_prediction=coverage, mixed_prediction=no_extra_loss)


def run(folder):
    new, related, development = evaluate(folder, BF32)
    check_six(new, dict(present=(84, 122, 25), mixed=(80, 102, 96), global_twenty=(18, 20, 0)))
    check_six(related, dict(present=(31, 46, 0), mixed=(32, 40, 0), global_twenty=(19, 20, 0)))
    check_six(development, dict(present=(109, 151, 0), mixed=(113, 134, 0), global_twenty=(20, 20, 0)))
    return dict(**predictions(new), new=new, related=related, development=development)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Directory with BF-24 and BF-23 displays and XI.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2))
