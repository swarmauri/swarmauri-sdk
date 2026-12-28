import pytest
from pathlib import Path
from importlib.metadata import distribution
import runpy
from swarmauri_evaluator_candidate import CandidateEvaluator


@pytest.mark.unit
def test_registration():
    dist = distribution("swarmauri_evaluator_candidate")
    assert dist.version == "0.1.0"
    (entry,) = dist.entry_points.select(
        group="swarmauri.evaluators", name="CandidateEvaluator"
    )
    assert entry.load() is CandidateEvaluator


@pytest.mark.unit
@pytest.mark.parametrize(
    "script, expected", [("quick_start", "ready"), ("usage", "indeterminate")]
)
def test_examples(script, expected, capsys):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs/readme" / (script + ".py")),
        run_name="__main__",
    )
    assert capsys.readouterr().out.strip() == expected


@pytest.mark.unit
def test_contract():
    from swarmauri_evaluationrecords_default import (
        EvaluationContext,
        SubjectRef,
    )

    ctx = EvaluationContext(
        SubjectRef("repo", "demo", "r1"), "files", "v1", "run"
    )
    from swarmauri_evaluationrecords_default.subjects import Candidate
    from swarmauri_evaluationrecords_default import (
        CheckResult,
        Expectation,
        EvaluationObservation as Observation,
        Evidence,
    )

    def check(revision):
        evidence = Evidence("tests", revision, "pytest", "verified")
        row = CheckResult(
            Expectation("api", "pass", "tests"),
            "pass",
            "tests",
            Observation("pass", evidence),
        )
        return CandidateEvaluator().evaluate(Candidate(ctx, (row,)))

    assert check("r0").coverage == 0
    with pytest.raises(ValueError):
        Candidate(ctx, ())
