"""Validate record identity, portable payloads and component registration."""

from swarmauri_core.programs.IProgram import IProgram
from unittest.mock import Mock
from swarmauri_evaluatorresult_evalresult import EvalResult
from importlib.metadata import distribution
from pathlib import Path
import json
import runpy

import pytest

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base import evaluator_results as bases
from swarmauri_core import evaluator_results as contracts
from swarmauri_base.evaluator_results.structured import as_program_result
import swarmauri_evaluationrecords_default as records

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,group",
    [
        ("SubjectRef", "swarmauri.subject_refs"),
        ("EvaluationContext", "swarmauri.evaluation_contexts"),
        ("Expectation", "swarmauri.expectations"),
        ("Evidence", "swarmauri.evidence"),
        ("EvaluationObservation", "swarmauri.evaluation_observations"),
        ("Finding", "swarmauri.findings"),
        ("CheckResult", "swarmauri.check_results"),
        ("EvaluationResult", "swarmauri.evaluation_results"),
    ],
)
def test_wiring(name, group):
    contract = getattr(contracts, "I" + name)
    base = getattr(bases, name + "Base")
    leaf = getattr(records, name)
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    installed = distribution("swarmauri_evaluationrecords_default")
    assert installed.version == records.__version__
    (entry,) = installed.entry_points.select(name=name, group=group)
    assert entry.load() is leaf


def example(name):
    path = Path(__file__).parents[2] / "docs" / "readme" / (name + ".py")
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
    assert report.revised(name="debug") == report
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
