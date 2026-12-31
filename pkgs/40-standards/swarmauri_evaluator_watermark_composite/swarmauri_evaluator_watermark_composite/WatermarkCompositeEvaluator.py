from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.ThresholdEvaluatorBase import (
    AssessmentResult,
)


@ComponentBase.register_type(
    StructuredEvaluatorBase, "WatermarkCompositeEvaluator"
)
class WatermarkCompositeEvaluator(StructuredEvaluatorBase):
    """Combine distinct dimension results without masking failures."""

    type: Literal["WatermarkCompositeEvaluator"] = (
        "WatermarkCompositeEvaluator"
    )
    required: tuple[str, ...] = ()

    def evaluate(
        self, subject: list[AssessmentResult], **kwargs
    ) -> AssessmentResult:
        checks = {}
        for item in subject:
            if (
                not isinstance(item, AssessmentResult)
                or item.dimension in checks
            ):
                raise ValueError("Expected distinct assessment results")
            if item.status not in ("pass", "fail", "unknown"):
                raise ValueError("Invalid assessment status")
            checks[item.dimension] = item.status
        for key in self.required:
            checks.setdefault(key, "unknown")
        return AssessmentResult.combine("composite", checks)
