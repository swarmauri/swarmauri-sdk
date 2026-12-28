from swarmauri_evaluator_drift import DriftEvaluator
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
    "drift",
    Expectation("query", "Check query drift", "contract"),
    Evidence("query.log", "v1", "test", "verified"),
    ("v2", "v1"),
)
subject = Assessment(context, (item,))
print(DriftEvaluator().evaluate(subject).verdict)
