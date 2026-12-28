from swarmauri_evaluator_correctness import CorrectnessEvaluator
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
    "correctness",
    Expectation("query", "Check query correctness", "contract"),
    Evidence("query.log", "v1", "test", "verified"),
    (42, 42),
)
subject = Assessment(context, (item,))
print(CorrectnessEvaluator().evaluate(subject).verdict)
