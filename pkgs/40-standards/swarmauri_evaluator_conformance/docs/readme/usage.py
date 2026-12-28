from swarmauri_evaluator_conformance import ConformanceEvaluator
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
    "conformance",
    Expectation("query", "Check query conformance", "contract"),
    Evidence("query.log", "v1", "test", "verified"),
    (False,),
)
subject = Assessment(context, (item,))
print(ConformanceEvaluator().evaluate(subject).verdict)
