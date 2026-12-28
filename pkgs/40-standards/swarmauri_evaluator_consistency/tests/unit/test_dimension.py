import pytest
from swarmauri_evaluator_consistency import ConsistencyEvaluator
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
    "consistency",
    Expectation("query", "Check query consistency", "contract"),
    Evidence("query.log", "v1", "test", "verified"),
    ("v1", "v1"),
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
    report = ConsistencyEvaluator().evaluate(Assessment(context, (c,)))
    assert report.children[0].outcome == expected
    assert report.coverage == float(expected == "pass")
    assert report.score == (1 if expected == "pass" else None)
    failure = ConsistencyEvaluator().evaluate(
        Assessment(context, (replace(item, values=("v1", "v2")),))
    )
    assert failure.score == 0
    assert failure.measurements["consistency"] == 0.0
    assert failure.children[0].finding.severity == "blocker"
