from swarmauri_evaluator_consistency import ConsistencyEvaluator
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
    ("v1", "v2"),
)
subject = Assessment(context, (item,))
print(ConsistencyEvaluator().evaluate(subject).verdict)
