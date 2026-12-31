from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.ThresholdEvaluatorBase import (
    ThresholdEvaluatorBase,
    AssessmentResult,
)


@ComponentBase.register_type(
    StructuredEvaluatorBase, "WatermarkDetectionEvaluator"
)
class WatermarkDetectionEvaluator(ThresholdEvaluatorBase):
    """Evaluate the detection criteria selected by the caller."""

    type: Literal["WatermarkDetectionEvaluator"] = (
        "WatermarkDetectionEvaluator"
    )
    dimension: ClassVar[str] = "detection"
    metrics: ClassVar[frozenset[str]] = frozenset(
        [
            "precision",
            "recall",
            "f1",
            "roc_auc",
            "confidence",
            "false_positive",
            "miss_rate",
            "incorrect_rate",
        ]
    )
    lower_is_better: ClassVar[frozenset[str]] = frozenset(
        ["false_positive", "miss_rate", "incorrect_rate"]
    )
    thresholds: dict[str, float] = {"false_positive": 1e-06}

    def interval(self, lower: float, upper: float) -> AssessmentResult:
        """Resolve a rate only if its entire interval supports a decision."""
        self.validate_thresholds()
        if set(self.thresholds) != {"false_positive"}:
            raise ValueError("Interval requires only false_positive")
        if (
            isinstance(lower, bool)
            or isinstance(upper, bool)
            or not 0 <= lower <= upper <= 1
        ):
            raise ValueError("Invalid probability interval")
        limit = self.thresholds["false_positive"]
        verdict = (
            "pass"
            if upper <= limit
            else "fail"
            if lower > limit
            else "unknown"
        )
        return AssessmentResult.combine(
            self.dimension,
            {"false_positive": verdict},
            {"lower": lower, "upper": upper},
            {"false_positive": limit},
        )
