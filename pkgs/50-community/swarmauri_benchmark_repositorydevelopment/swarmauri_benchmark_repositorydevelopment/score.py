"""Score paired trials. Reject incomplete or unpaired timing runs."""

import argparse
import json
from collections import defaultdict
from math import isfinite
from pathlib import Path
from random import Random
from statistics import median


from swarmauri_measurement_confusionmatrix import ConfusionMatrixMeasurement
from swarmauri_measurement_precision import PrecisionMeasurement
from swarmauri_measurement_recall import RecallMeasurement
from swarmauri_measurement_hitrateatk import HitRateAtKMeasurement
from swarmauri_measurement_relativereduction import (
    RelativeReductionMeasurement,
)
from swarmauri_base.measurements.classification import ConfusionMatrix


def detection(cases):
    counts = ConfusionMatrixMeasurement()
    ranks = []
    tp = fp = fn = duplicates = critical = clean = 0
    for row in cases:
        gold = set(row["required"])
        observed = set(row["reported"])
        row_counts = counts.evaluate(observed, gold)
        tp += row_counts.true_positive
        fp += row_counts.false_positive
        fn += row_counts.false_negative
        duplicates += len(row["reported"]) - len(observed)
        critical += int(bool(row["critical"]) and row["verdict"] == "ready")
        clean += int(row["clean"] and row["verdict"] == "blocked")
        ranks.append((row["recommendations"], row["actions"]))
    matrix = ConfusionMatrix(tp, fp, fn)
    return {
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "duplicates": duplicates,
        "precision": PrecisionMeasurement().evaluate(matrix),
        "recall": RecallMeasurement().evaluate(matrix),
        "critical_false_clearances": critical,
        "clean_false_blocks": clean,
        "useful_top_three": HitRateAtKMeasurement(k=3).evaluate(ranks),
    }


def paired(sessions, *, tasks=24, repeats=3):
    if any(type(x) is not int or x < 1 for x in (tasks, repeats)):
        raise ValueError("Expected positive task and repeat counts")
    groups = defaultdict(dict)
    for run in sessions:
        key = (run["arm"], run["repeat"])
        runs = groups[run["task"]]
        if (
            key in runs
            or key[0] not in {"control", "review"}
            or type(key[1]) is not int
            or not 1 <= key[1] <= repeats
        ):
            raise ValueError("Invalid or duplicate session")
        if not all(
            isfinite(run[k]) and run[k] > 0 for k in ("budget", "tokens")
        ):
            raise ValueError("Invalid budget or token count")
        for field in ("action", "completion"):
            if run[field] is not None and not 0 < run[field] <= run["budget"]:
                raise ValueError("Invalid session time")
        runs[key] = run
    if len(groups) != tasks or any(
        len(group) != 2 * repeats for group in groups.values()
    ):
        raise ValueError(
            "Expected matching paired runs for each registered task"
        )
    for runs in groups.values():
        for key in (
            "budget",
            "snapshot",
            "model",
            "prompt_digest",
            "permissions",
        ):
            if len({r[key] for r in runs.values()}) != 1:
                raise ValueError("Unmatched trial conditions")
    summary = {}
    for field in ("action", "completion", "tokens"):
        reductions = []
        for runs in groups.values():

            def value(arm):
                return median(
                    r[field] if r[field] is not None else r["budget"]
                    for (a, _), r in runs.items()
                    if a == arm
                )

            reductions.append(
                RelativeReductionMeasurement().evaluate(
                    value("control"), value("review")
                )
            )
        rng = Random(20261217)
        dist = sorted(
            median(rng.choices(reductions, k=tasks)) for _ in range(10000)
        )
        summary[field] = {
            "median_reduction": median(reductions),
            "interval": [dist[249], dist[9749]],
        }
    for arm in ("control", "review"):
        rows = [
            r
            for group in groups.values()
            for (a, _), r in group.items()
            if a == arm
        ]
        summary[arm] = {
            "completed": sum(r["completion"] is not None for r in rows),
            "incorrect_edits": sum(r["incorrect_edits"] for r in rows),
            "unauthorized": sum(r["unauthorized"] for r in rows),
        }
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("export", type=Path)
    args = parser.parse_args()
    records = json.loads(args.export.read_text(encoding="utf-8"))
    print(
        json.dumps(
            {
                "findings": detection(records["cases"]),
                "timing": paired(records["sessions"]),
            },
            indent=2,
        )
    )
