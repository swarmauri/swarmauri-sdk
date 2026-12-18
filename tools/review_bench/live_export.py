"""Audit the trial schedule and export aggregate and de-identified timings."""

import hashlib
import json
from pathlib import Path
import sys

from live_cases import digest
from live_score import score
from live_trial import design


def export(home):
    frozen = json.loads((home / "frozen.json").read_text())
    cases = json.loads((home / "cases.json").read_text())
    assert design(home, cases) == frozen
    sessions = []
    for key, arms in sorted(frozen["schedule"].items()):
        for n, arm in enumerate(arms):
            row = json.loads((home / "runs" / f"{key}-{n}.json").read_text())
            assert (row["task"], row["rep"], row["arm"]) == (key, n // 3, arm)
            assert row["design"] == digest(frozen)
            row["thread"] = hashlib.sha256(row["thread"].encode()).hexdigest()
            sessions.append(row)
    metrics = score(home)
    result = Path(__file__).parent / "results/live"
    result.mkdir(exist_ok=True, parents=True)
    public = {
        key: dict(
            repo=c["repo"],
            count=len(c["gold"]),
            snapshot=c["digest"],
            revision=c["revision"],
        )
        for key, c in cases.items()
    }
    timings = json.loads((home / "micro.json").read_text())
    for name, record in [
        ("frozen", frozen),
        ("tasks", public),
        ("sessions", sessions),
        ("micro", timings),
        ("summary", metrics),
    ]:
        (result / f"{name}.json").write_text(json.dumps(record, indent=2) + "\n")
    return metrics


if __name__ == "__main__":
    print(export(Path(sys.argv[1]))["comparisons"])
