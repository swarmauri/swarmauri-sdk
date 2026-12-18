"""Exercise admission and audit the recorded pilot without replaying it."""

import json
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pytest
from session_budget import LocalPilot


@pytest.mark.unit
def test_budget():
    pilot = LocalPilot()
    for tokens in (1, 1000):
        with pytest.raises(RuntimeError, match="disabled"):
            pilot.start(tokens=tokens)
    for tokens in (1001, -1, True, 0.5):
        with pytest.raises(ValueError):
            pilot.start(tokens=tokens)
    with ThreadPoolExecutor(max_workers=6) as pool:
        starts = [pool.submit(pilot.start) for _ in range(6)]
    assert sorted(f.result() for f in starts if not f.exception()) == list(range(1, 6))
    assert sum(isinstance(f.exception(), RuntimeError) for f in starts) == 1


@pytest.mark.unit
def test_pilot_receipt():
    data = json.loads(
        (Path(__file__).parent / "results/npm_pilot.json").read_text(
            encoding="utf-8-sig"
        )
    )
    runs = data["local_runs"]
    assert data["model_sessions"] == 0
    assert sorted(r["session"] for r in runs.values()) == list(range(1, 6))
    assert all(r["tokens"] == 0 for r in runs.values())

    def passed(name):
        return {key for key, ok in runs[name]["checks"].items() if ok}

    base = passed("baseline")
    a, b = passed("scope"), passed("detail")
    assert a & b == base and a - base and b - base
    assert set(data["selected"]) == {"scope", "detail"}
    assert set(data["verified_gains"]) == (a | b) - base
    assert (
        a | b
        == passed("combined")
        == passed("integrated")
        == set(runs["baseline"]["checks"])
    )
