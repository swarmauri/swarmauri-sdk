"""Validate record identity, portable payloads and component registration."""

import json
import runpy
from pathlib import Path
from unittest.mock import Mock

import pytest
from swarmauri_core.programs.IProgram import IProgram
from swarmauri_evaluatorresult_evalresult import EvalResult

import swarmauri_base.evaluator_results as records
from swarmauri_base.evaluator_results.structured import as_program_result

pytestmark = pytest.mark.unit


def example(name):
    path = (
        Path(__file__).parents[2]
        / "docs"
        / "values"
        / "evaluator_results"
        / (name + ".py")
    )
    return runpy.run_path(str(path))


def test_portable_nested_report():
    report = example("usage")["summary"]
    data = records.result_schema.dump_json(report)
    raw = json.loads(data)
    assert raw["schema_version"] == 1
    assert raw["context"]["subject"] == {
        "kind": "package",
        "id": "client",
        "revision": "rev-42",
    }
    assert raw["children"][0]["children"][0]["criterion"]["version"] == "1"
    assert not any(
        key in data
        for key in (b'"logger"', b'"resource"', b'"members"', b'"type"')
    )
    assert records.result_schema.validate_json(data) == report
    with pytest.raises(ValueError):
        records.result_schema.validate_python(raw | {"schema_version": 2})
    with pytest.raises(ValueError):
        report.revised(name="debug")
    with pytest.raises(ValueError):
        report.verdict = "blocked"


def test_legacy_score_conversion_and_required_gate():
    report = example("quick_start")["report"]
    check = report.children[0]
    assert check.criterion.mandatory
    assert not check.criterion.revised(authority="suggestion").mandatory
    assert check.criterion.revised(version="2") != check.criterion
    with pytest.raises(ValueError):
        as_program_result(report, None, result_factory=EvalResult)
    program = Mock(spec=IProgram)
    scored = as_program_result(
        report, program, lambda r: 0.75, result_factory=EvalResult
    )
    assert type(scored) is EvalResult
    assert scored.program is program
    assert scored.score == 0.75
    assert scored.metadata == report.to_payload()
    assert scored.metadata["score"] is None


def test_required_ids_and_finding_round_trip():
    with pytest.raises(ValueError):
        records.SubjectRef(kind="file", revision="r")
    with pytest.raises(ValueError):
        records.Expectation(expected="ok", source="spec")
    check = example("quick_start")["check"]
    finding = records.Finding("id", "api", "blocker", "restore", "retry")
    failed = check.revised(outcome="fail", finding=finding)
    assert records.CheckResult(**failed.to_payload()) == failed
    assert failed.finding.item == ""
    assert check.finding is None
