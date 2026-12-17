"""Guard inspected edits, schedule balance and benchmark timing replay."""

import json
from pathlib import Path
from statistics import median

import pytest

from live_cases import digest, materialize
from live_trial import schedule, verify, ARMS
from live_score import reductions


@pytest.mark.unit
def test_release_readback(tmp_path):
    case = dict(
        files={"pkg/__init__.py": '__version__ = "old"'},
        gold={"pkg/__init__.py": "new", "pkg/py.typed": ""},
    )
    materialize(tmp_path, case)
    assert verify(tmp_path, case, case["gold"]) == (True, False, False)
    assert verify(tmp_path, case, {}) == (False, True, False)
    assert verify(tmp_path, case, dict(case["gold"], extra="")) == (False, True, False)
    (tmp_path / "extra").touch()
    assert verify(tmp_path, case, case["gold"]) == (False, False, True)


@pytest.mark.unit
def test_all_arms_each_position():
    for sequence in schedule(range(30)).values():
        for i in range(3):
            assert set(sequence[i::3]) == set(ARMS)
            assert set(sequence[3 * i : 3 * i + 3]) == set(ARMS)


@pytest.mark.unit
def test_replay_live_export():
    root = Path(__file__).parent / "results/live"

    def read(name):
        return json.loads((root / (name + ".json")).read_text())

    frozen = read("frozen")
    rows = read("sessions")
    metrics = read("summary")
    tasks = read("tasks")
    assert len(rows) == len({r["thread"] for r in rows}) == 270
    assert sum(not t["count"] for t in tasks.values()) == 6
    assert sum(t["count"] for t in tasks.values()) == 31
    assert all(r["design"] == digest(frozen) for r in rows)
    for pair, left, right in [
        ("quality_vs_plain", "plain", "quality"),
        ("quality_vs_evidence", "evidence", "quality"),
        ("evidence_vs_plain", "plain", "evidence"),
    ]:
        for field in ["action", "completion", "tokens"]:
            values = []
            for k in tasks:
                times = {}
                for arm in (left, right):
                    data = [r for r in rows if r["task"] == k and r["arm"] == arm]
                    assert len(data) == 3
                    times[arm] = median(
                        frozen["budget"] if r[field] is None else r[field] for r in data
                    )
                values.append(1 - times[right] / times[left])
            assert metrics["comparisons"][pair][field] == reductions(values)


@pytest.mark.unit
def test_direct_check_without_model_or_shell(tmp_path, monkeypatch):
    import subprocess
    from live_trial import direct

    def reject(*args, **kwargs):
        pytest.fail("Local metadata checks must not spawn a process")

    monkeypatch.setattr(subprocess, "Popen", reject)
    assert direct(tmp_path, ["."], []) is None
    (tmp_path / "pyproject.toml").write_text('[project]\nname="demo"\nversion="2"')
    (tmp_path / "demo").mkdir()
    init = tmp_path / "demo/__init__.py"
    init.write_text('__version__ = "1"')
    assert direct(tmp_path, ["."], []) == {"demo/__init__.py": "2"}
    init.write_text('__version__ = "2"')
    assert direct(tmp_path, ["."], []) == {}


@pytest.mark.unit
def test_direct_benchmark_matches_frozen_cases():
    root = Path(__file__).parent / "results/live"
    cases = json.loads((root / "tasks.json").read_text())
    batches = json.loads((root / "direct.json").read_text())["batches"]
    assert len(batches) == 9
    for batch in batches:
        assert batch["tasks"].keys() == cases.keys()
        for key, row in batch["tasks"].items():
            assert row["verified"] and not row["unknown"]
            assert row["edits"] == cases[key]["count"]


@pytest.mark.unit
def test_archived_trial_sources_match_frozen_hashes():
    from hashlib import sha256

    root = Path(__file__).parent / "results/live"
    files = json.loads((root / "frozen.json").read_text())["files"]
    for name in ("collector.py", "history_trial.py", "live_trial.py"):
        digest, = (v for k, v in files.items() if Path(k).name == name)
        assert sha256((root / (name + ".txt")).read_bytes()).hexdigest() == digest
