"""Replay the prospective integration trial without agent or server access."""

import json
from pathlib import Path

import pytest
from history_trial import digest
from history_audit import summarize
from integration_audit import detection
from integration_trial import options


@pytest.mark.unit
def test_dependency_match_requires_exact_consumer_and_target():
    case = dict(
        kind="sources",
        scope="app/pyproject.toml",
        files={"app/pyproject.toml": "", "other/pyproject.toml": ""},
        gold={"lib": "../lib"},
    )
    lead = dict(
        line=4,
        path=case["scope"],
        dependency="lib",
        kind="dependency_source",
        expected="../lib",
    )
    report = dict(route="review", leads=[lead], omitted=0, unparsed_count=0)
    assert detection(case, report)["matched"] == 1
    lead["path"] = "other/pyproject.toml"
    assert detection(case, report)["matched"] == 0
    assert options(case) == dict(
        focus="dependencies", consumer=case["scope"], standalone=True
    )


@pytest.mark.unit
def test_frozen_integration_run():
    root = Path(__file__).parent / "results" / "integration"

    def read(name):
        return json.loads((root / (name + ".json")).read_text())

    design = read("design")
    assert (
        digest(design)
        == "3dc17409ff4aa175f51e156b47b012ddb5bc8ff5f2817805fae7cdaf920c5f72"
    )
    assert len(set(design["labels"])) == 1
    coverage = read("coverage")
    rows = read("sessions")
    assert len(rows) == 144
    assert len(design["tasks"]) == len(coverage) == 24
    for row in rows:
        task = design["tasks"][row["task"]]
        assert task["snapshot"] == row["snapshot"]
        assert task["prompt"] == row["prompt_digest"]
        assert row["design"] == digest(design)
        assert task["edits"] == coverage[row["task"]]["required"]
        assert not {"answer", "trace", "session", "server"}.intersection(row)
    assert read("summary") == summarize(rows, coverage)
