"""Offline regression tests for prospective grading and paired export integrity."""

import json
from pathlib import Path
import pytest
from history_grade import grade, parse
from history_trial import digest
from history_audit import summarize


@pytest.mark.unit
@pytest.mark.parametrize(
    "kind,gold,answer",
    [
        ("imports", {"a/test.py": "pkg"}, {"./a\\test.py": "pkg"}),
        ("facade", {"public.Name": "pkg.Name"}, {"public.Name": "pkg:Name"}),
        ("sources", {"dep": "../../lib/dep"}, {"dep": "../../lib/./dep/"}),
    ],
)
def test_equivalence(kind, gold, answer):
    case = {"kind": kind, "gold": gold}
    assert grade(case, answer) == (True, True, 0)
    assert grade(case, {**answer, "extra": "unexpected"}) == (True, False, 1)
    assert grade(case, {}) == (False, False, 0)
    assert grade(case, {"wrong": "unexpected"}) == (False, False, 1)


@pytest.mark.unit
def test_foreign_or_ambiguous_output():
    assert parse('{"a":"1","a":"2"}') is None
    assert parse("invalid") is None
    case = {"kind": "imports", "gold": {"a": "pkg"}}
    assert grade(case, {"a": "pkg", "./a": "pkg"}) == (True, False, 1)
    assert grade({**case, "gold": {}}, {}) == (True, True, 0)
    assert grade({**case, "gold": {}}, None) == (False, False, 1)


@pytest.mark.unit
def test_historical_export():
    root = Path(__file__).parent / "results" / "history"

    def read(name):
        return json.loads((root / (name + ".json")).read_text())

    design = read("design")
    assert (
        digest(design)
        == "742cde208b2e25f3b4da934a173bfab8e92030f63ffcba1b06a43eaec4248483"
    )
    assert len(set(design["labels"])) == 1
    assert len(design["tasks"]) == 24
    rows = read("sessions")
    coverage = read("coverage")
    assert len(rows) == 144
    for row in rows:
        task = design["tasks"][row["task"]]
        assert row["design"] == digest(design)
        assert task["snapshot"] == row["snapshot"]
        assert task["prompt"] == row["prompt_digest"]
        assert task["edits"] == coverage[row["task"]]["required"]
        assert not {"answer", "trace", "session", "server"}.intersection(row)
    assert summarize(rows, coverage) == read("summary")
