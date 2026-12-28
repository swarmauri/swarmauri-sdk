from swarmauri_evaluator_redundancy import RedundancyEvaluator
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
    "redundancy",
    Expectation("query", "Check query redundancy", "contract"),
    Evidence("query.log", "v1", "test", "verified"),
    (True, False),
)
subject = Assessment(context, (item,))
print(RedundancyEvaluator().evaluate(subject).verdict)
