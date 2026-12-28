from swarmauri_evaluator_freshness import FreshnessEvaluator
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
    (61, 60),
)
subject = Assessment(context, (item,))
print(FreshnessEvaluator().evaluate(subject).verdict)
