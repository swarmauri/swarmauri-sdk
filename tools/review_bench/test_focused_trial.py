"""Recompute both frozen experiments without running an agent."""

import json
from pathlib import Path
import pytest
from history_trial import digest
from history_audit import summarize

ROOT = Path(__file__).parent / "results"


@pytest.mark.unit
@pytest.mark.parametrize(
    "directory,fingerprint",
    [
        ("focused", "55d15277c19916bc1e2b5a2cc6ec8d4da2b7f0fa9b645184da617ff2d4e1b0f2"),
        (
            "focused_repeat",
            "7ba62f4b12adfd586e9c047acb478916707ded31ac6ba597b2c5ae9decfa5d8e",
        ),
    ],
)
def test_focused_gate_replay(directory, fingerprint):
    def read(name):
        return json.loads((ROOT / directory / (name + ".json")).read_text())

    frozen = read("design")
    assert digest(frozen) == fingerprint
    assert len(set(frozen["labels"])) == 1
    rows = read("sessions")
    tasks = read("coverage")
    assert len(rows) == 144 and len(tasks) == 24
    for row in rows:
        case = frozen["tasks"][row["task"]]
        assert case["snapshot"] == row["snapshot"]
        assert case["prompt"] == row["prompt_digest"]
        assert row["design"] == digest(frozen)
        assert case["edits"] == tasks[row["task"]]["required"]
        assert not {"answer", "trace", "session", "server"}.intersection(row)
    assert read("summary") == summarize(rows, tasks)


@pytest.mark.unit
def test_separate_search_diagnostic():
    from search_pilot import summarize as diagnostic

    saved = json.loads((ROOT / "search_pilot.json").read_text())
    assert (
        digest(saved["protocol"])
        == "87bb918de92421c3b797cce3b006e63c2240cf1143a0e71a7302f0e353bfc65a"
    )
    assert diagnostic(saved["rows"]) == saved["summary"]


@pytest.mark.unit
def test_same_workload_and_single_guide_change():
    first, second = [
        json.loads((ROOT / d / "design.json").read_text())
        for d in ("focused", "focused_repeat")
    ]
    files = first.pop("files")
    other = second.pop("files")
    assert first == second
    assert files.keys() == other.keys()
    assert [k for k in files if files[k] != other[k]] == [
        "plugins/swarmauri-review/references/verify-brief.md"
    ]


@pytest.mark.unit
def test_diagnostics_preserve_exit_codes_without_output():
    from history_trial import command_failures

    commands = [
        dict(exit_code=0, aggregated_output="cannot find path"),
        dict(exit_code=-1, aggregated_output="Cannot find path PRIVATE"),
        dict(exit_code=1),
    ]
    assert list(command_failures(commands)) == [
        dict(index=1, exit_code=-1, signal="path_missing"),
        dict(index=2, exit_code=1, signal="no_output"),
    ]
