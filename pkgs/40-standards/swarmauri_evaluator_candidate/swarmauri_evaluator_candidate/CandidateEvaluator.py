from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.CompositeEvaluatorBase import (
    CompositeEvaluatorBase,
)
from swarmauri_core.evaluators.ICandidateEvaluator import ICandidateEvaluator
from swarmauri_evaluationrecords_default.subjects import (
    Candidate,
    EvaluationReport,
)


@ComponentBase.register_type(StructuredEvaluatorBase, "CandidateEvaluator")
class CandidateEvaluator(StructuredEvaluatorBase, ICandidateEvaluator):
    """Evaluate candidate checks with revision-aware evidence and
    mandatory conditions."""

    type: Literal["CandidateEvaluator"] = "CandidateEvaluator"

    def evaluate(self, subject: Candidate, **kwargs) -> EvaluationReport:
        return CompositeEvaluatorBase.aggregate(
            subject.context, subject.checks
        )
