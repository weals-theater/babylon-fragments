"""BF-17. Veto weak two-pair suggestions only when warnings coincide."""
import argparse
import json
from pathlib import Path

import false_alert_cost as bf16
from pair_support import DIGESTS, check_split
from tablet_readings import prepare, read_snapshot
from withdrawal_across_works import screen

RULES = ("exclusive", "weak", "close", "overlap", "both")


def decide(query, pool):
    """Any qualifying top reading can protect the original winning row."""
    hit = bf16.decide(query, pool)
    if "exclusive" not in hit.passed:
        return hit
    weak = "three" not in hit.passed and "half_either" not in hit.passed
    close = "lead_two" not in hit.passed
    overlap = "separate" not in hit.passed
    vetoes = dict(weak=weak, close=weak and close, overlap=weak and overlap,
                  both=weak and close and overlap)
    keep = {name for name, veto in vetoes.items() if not veto}
    return bf16.Decision(hit.row, hit.passed | keep, hit.exclusive)


def assess(counts):
    """Count held-out errors and opportunity costs separately."""
    base = counts["exclusive"]
    costs = {}
    for rule in RULES[1:]:
        kept = counts[rule]
        if kept["correct_on_induced"] != base["correct_on_induced"]:
            raise ValueError("A correct winner beating a two-pair rival was lost")
        diff = {key: base[key] - kept[key] for key in
                ("induced", "stable", "missing_row", "correct", "wrong", "missing_work")}
        costs[rule] = dict(removed=diff, spared=kept["spared"], breaches={
            limit: not bf16.within_budget(base["correct"], kept["correct"], limit)
            if base["correct"] else None for limit in (5, 10)})
    return dict(baseline=base, costs=costs)


def challenge(folder):
    editions = {k: read_snapshot(folder / (k + ".json"), h) for k, h in DIGESTS.items()}
    check_split(editions.values())
    other, _ = prepare(editions["ishtar"], keep_tokens=True, skip_omitted=True)
    controls = [(row, tokens) for _, row, tokens in other]
    if len(controls) != 219:
        raise ValueError("Ištar reference panel changed")
    results = {}
    for name in ("XI", "XII"):
        readings, audit = screen(editions[name])
        queries, counts = bf16.evaluate(readings, controls, classify=decide, rules=RULES)
        base = counts["exclusive"]
        if name == "XI" and (queries, base["correct"], base["wrong"], base["missing_row"],
                             base["induced"], base["missing_work"]) != (106, 54, 5, 12, 5, 14):
            raise ValueError("XI checkpoint changed")
        results[name] = dict(screen=audit, queries=queries, **assess(counts))
    return results


def run(folder):
    panel = bf16.panel_counts(folder, classify=decide, rules=RULES)
    pooled = assess(bf16.pool_counts(panel.values(), RULES))
    base = pooled["baseline"]
    if (base["correct"], base["wrong"], base["correct_on_induced"]) != (905, 91, 85):
        raise ValueError("BF-16 correct-location checkpoint changed")
    primary = pooled["costs"]["weak"]["removed"]
    passed = 5 * primary["induced"] >= base["induced"] and 10 * primary["correct"] <= base["correct"]
    return dict(prediction_met=passed, pooled=pooled,
                works={name: assess(counts) for name, counts in panel.items()},
                challenge=challenge(folder))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="BF-15 snapshots and Gilgameš XII.json")
    print(json.dumps(run(parser.parse_args().folder), indent=2, ensure_ascii=False))
