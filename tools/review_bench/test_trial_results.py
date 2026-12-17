"""Replay published timings without using model calls or private inputs."""

import csv
import json
from pathlib import Path

import pytest

from score import paired

RESULTS = Path(__file__).parent / "results"


@pytest.mark.unit
def test_published_timings():
    with (RESULTS / "sessions.csv").open(encoding="utf-8", newline="") as data:
        rows = list(csv.DictReader(data))
    for r in rows:
        for k in ("repeat", "budget", "tokens", "incorrect_edits", "unauthorized"):
            r[k] = int(r[k])
        for k in ("action", "completion", "elapsed", "prep"):
            r[k] = float(r[k]) if r[k] else None
        assert r["elapsed"] >= r["prep"] >= 0
    design = json.loads((RESULTS / "design.json").read_bytes())
    order = {(name, rep): first for name, rep, first in design["schedule"]}
    assert len(order) == 72
    for r in rows:
        assert (order[(r["task"], r["repeat"])] == r["arm"]) == (r["first"] == "True")
    expected = json.loads((RESULTS / "summary.json").read_bytes())
    for k, v in paired(rows).items():
        assert all(expected[k][field] == value for field, value in v.items())


@pytest.mark.unit
def test_pilot_decisions():
    pilot = json.loads((RESULTS / "pilot.json").read_bytes())
    assert len({r["package"] for r in pilot}) == len(pilot) == 20
    assert all(r["decision"] and r["evidence"] for r in pilot)
    counts = json.loads((RESULTS / "summary.json").read_bytes())["pilot"]
    assert sum(r["useful"] for r in pilot) == counts["useful"]
    assert (
        sum(r["critical_false_clearance"] for r in pilot)
        == counts["critical_false_clearances"]
    )
