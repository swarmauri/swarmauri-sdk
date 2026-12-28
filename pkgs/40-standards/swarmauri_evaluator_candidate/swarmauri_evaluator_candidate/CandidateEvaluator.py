from swarmauri_core.evaluator_results.IEvaluationResult import (
    IEvaluationResult,
)
from swarmauri_core.evaluators.subjects import Candidate as CoreCandidate
import swarmauri_evaluationrecords_default as default_records
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.CompositeEvaluatorBase import (
    CompositeEvaluatorBase,
)
from swarmauri_core.evaluators.ICandidateEvaluator import ICandidateEvaluator


@ComponentBase.register_type(StructuredEvaluatorBase, "CandidateEvaluator")
class CandidateEvaluator(ICandidateEvaluator, CompositeEvaluatorBase):
    """Evaluate candidate checks with revision-aware evidence and
    mandatory conditions."""

    records = default_records
    type: Literal["CandidateEvaluator"] = "CandidateEvaluator"

    def evaluate(self, subject: CoreCandidate, **kwargs) -> IEvaluationResult:
        return self.aggregate(subject.context, subject.checks)
