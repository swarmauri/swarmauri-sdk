"""Keep labels and unredacted inputs out of the evaluated checkout."""

import csv
import json
import sys
from collections import Counter
from pathlib import Path
from statistics import median

from score import paired

home = Path(sys.argv[1])
out = Path(__file__).parent / "results"
out.mkdir(exist_ok=True)
data = json.loads((home / "results.json").read_bytes())
pilot = json.loads((home / "pilot.json").read_bytes())
reviewers = [
    json.loads((home / f"pilot_{suffix}.json").read_bytes()) for suffix in ("a", "b")
]
decisions = [r for reviewer in reviewers for r in reviewer]
assert len(decisions) == len(pilot) == 20
assert [r["package"] for r in pilot] == [r["package"] for r in decisions]
for review, decision in zip(pilot, decisions):
    decision["revision"] = review["revision"]
    decision["verdict"] = review["verdict"]
    decision["exceptions"] = [x for x in review["observations"] if x[1] != "pass"]
(out / "pilot.json").write_text(json.dumps(decisions, indent=2) + "\n", encoding="utf8")
sessions = [
    {k: v for k, v in r.items() if k not in {"answer", "correct", "findings"}}
    for r in data["sessions"]
]
assert len(sessions) == 144
metrics = data["metrics"]
replay = paired(sessions)
for key in replay:
    assert all(metrics[key][k] == value for k, value in replay[key].items())
metrics["pilot"] = {
    "reviews": len(decisions),
    "useful": sum(d["useful"] for d in decisions),
    "critical_false_clearances": sum(d["critical_false_clearance"] for d in decisions),
}
metrics["conditional"] = {}
for arm in ("control", "review"):
    for first in (True, False):
        group = [x for x in sessions if x["arm"] == arm and x["first"] == first]
        metrics["conditional"][arm + ("_first" if first else "_second")] = {
            "n": len(group),
            "seconds": median(r["completion"] or r["budget"] for r in group),
        }
metrics["case_counts"] = dict(Counter(c["id"][0] for c in data["cases"]))
metrics["nonempty"] = sum(bool(c["required"]) for c in data["cases"])
metrics["majority_correct_action"] = sum(
    bool(set(c["actions"]) & set(c["recommendations"][:3])) for c in data["cases"]
)
metrics["static_nonempty"] = sum(
    bool(c["required"]) for c in data["cases"] if c["id"].startswith("T")
)
metrics["median_overhead_adjusted_seconds"] = median(
    r["review"] - r["review_prep"] - r["control"] for r in data["per_task"]
)
for name, rows in [("sessions", sessions), ("tasks", data["per_task"])]:
    with (out / f"{name}.csv").open("w", encoding="utf8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
(out / "summary.json").write_text(json.dumps(metrics, indent=2) + "\n", encoding="utf8")
(out / "design.json").write_text(
    json.dumps(data["schedule"], indent=2) + "\n", encoding="utf8"
)
print(json.dumps(metrics, indent=2))
