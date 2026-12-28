import pytest
from swarmauri_evaluator_freshness import FreshnessEvaluator
from dataclasses import replace
from swarmauri_base.evaluators.dimensions import Assessment, Criterion
from swarmauri_evaluationrecords_default import (
    EvaluationContext,
    SubjectRef,
    Expectation,
    Evidence,
)

context = EvaluationContext(
    SubjectRef("package", "demo", "v1"), "api", "release", "run"
)
item = Criterion(
    "freshness",
    Expectation("query", "Check query freshness", "contract"),
    Evidence("query.log", "v1", "test", "verified"),
    (60, 60),
)
subject = Assessment(context, (item,))


@pytest.mark.unit
@pytest.mark.parametrize(
    "level,revision,expected",
    [
        ("claimed", "v1", "unknown"),
        ("verified", "v0", "unknown"),
        ("observed", "v1", "pass"),
    ],
)
def test_evidence(level, revision, expected):
    c = replace(
        item, evidence=item.evidence.revised(level=level, revision=revision)
    )
    report = FreshnessEvaluator().evaluate(Assessment(context, (c,)))
    assert report.children[0].outcome == expected
    assert report.coverage == float(expected == "pass")
    assert report.score == (1 if expected == "pass" else None)
    failure = FreshnessEvaluator().evaluate(
        Assessment(context, (replace(item, values=(61, 60)),))
    )
    assert failure.score == 0
    assert failure.measurements["freshness"] == 0.0
    assert failure.children[0].finding.severity == "blocker"
