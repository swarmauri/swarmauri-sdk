"""Offline checks for discovery controls and grading."""

import pytest

from discovery_cases import generate, REG
from discovery_audit import replay, registry_valid


def fixture(i):
    return generate(
        [
            (f"provider_{j}", "swarmauri.services", f"P{j}", f"provider_{j}:P{j}")
            for j in range(12)
        ],
        i,
    )


@pytest.mark.unit
def test_discovery_trials():
    cases = [fixture(i) for i in range(24)]
    assert all(len(case["files"]) == 47 for case in cases)
    assert sum(len(c["edits"]) for c in cases) == 112
    assert sum(not c["edits"] for c in cases) == 2
    assert replay(cases[3], [])[:3] == (True, True, 0)
    assert replay(cases[0], [])[:3] == (False, False, 0)
    assert replay(cases[0], cases[0]["edits"])[:3] == (True, True, 0)


@pytest.mark.unit
def test_compatibility_preserved():
    case = next(c for c in map(fixture, range(24)) if "export" in c["kinds"])
    answer = [e.copy() for e in case["edits"]]
    edit = next(e for e in answer if e[0].endswith("__init__.py"))
    edit[2] += "\n" + edit[1]
    assert replay(case, answer)[:3] == (True, True, 0)
    edit[2] += "\nraise RuntimeError()"
    assert replay(case, answer)[:3] == (True, False, 1)
    assert replay(case, [["../outside", "a", "b"]])[:3] == (False, False, 1)


@pytest.mark.unit
def test_insertion_position():
    case = next(c for c in map(fixture, range(24)) if "missing" in c["kinds"])
    answer = [e.copy() for e in case["edits"]]
    assert registry_valid(case, answer)
    edit = next(e for e in answer if e[:2] == [REG, "}"])
    edit[2] = "}\n" + edit[2].splitlines()[0]
    assert not registry_valid(case, answer)


@pytest.mark.unit
def test_combined_registry_repair():
    case = next(
        c for c in map(fixture, range(24)) if {"missing", "registry"} <= set(c["kinds"])
    )
    answer = [e.copy() for e in case["edits"]]
    missing = next(e for e in answer if e[:2] == [REG, "}"])
    answer.remove(missing)
    stale = next(e for e in answer if e[0] == REG)
    stale[2] += "\n" + missing[2].splitlines()[0]
    assert replay(case, answer)[:3] == (True, True, 0)
    stale[2] += "\npass"
    assert not replay(case, answer)[1]


@pytest.mark.unit
def test_discovery_results_replay():
    import json
    from pathlib import Path
    from discovery_audit import summarize

    root = Path(__file__).parent / "results" / "discovery"
    rows = json.loads((root / "sessions.json").read_text())
    expected = json.loads((root / "summary.json").read_text())
    assert len(rows) == 144
    assert len({row["startup"] for row in rows}) == 1
    assert all(row["successful_commands"] > 0 for row in rows)
    assert all("trace" not in row and "answer" not in row for row in rows)
    for mode, result in summarize(rows).items():
        assert result == expected[mode]
    for rep in (1, 2, 3):
        assert (
            sum(r["first"] for r in rows if r["arm"] == "review" and r["repeat"] == rep)
            == 12
        )
