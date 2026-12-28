from swarmauri_evaluator_coverage import CoverageEvaluator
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
    "coverage",
    Expectation("query", "Check query coverage", "contract"),
    Evidence("query.log", "v1", "test", "verified"),
    (False,),
)
subject = Assessment(context, (item,))
print(CoverageEvaluator().evaluate(subject).verdict)
