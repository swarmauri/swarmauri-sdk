from swarmauri_evaluator_verifiability import VerifiabilityEvaluator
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
    "verifiability",
    Expectation("query", "Check query verifiability", "contract"),
    Evidence("query.log", "v1", "test", "verified"),
    (True, False),
)
subject = Assessment(context, (item,))
print(VerifiabilityEvaluator().evaluate(subject).verdict)
