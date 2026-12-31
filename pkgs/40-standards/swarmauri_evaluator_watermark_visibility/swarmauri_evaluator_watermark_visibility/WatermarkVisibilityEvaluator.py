from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.ThresholdEvaluatorBase import (
    ThresholdEvaluatorBase,
)


@ComponentBase.register_type(
    StructuredEvaluatorBase, "WatermarkVisibilityEvaluator"
)
class WatermarkVisibilityEvaluator(ThresholdEvaluatorBase):
    """Evaluate the visibility criteria selected by the caller."""

    type: Literal["WatermarkVisibilityEvaluator"] = (
        "WatermarkVisibilityEvaluator"
    )
    dimension: ClassVar[str] = "visibility"
    metrics: ClassVar[frozenset[str]] = frozenset(
        [
            "coverage",
            "strong_coverage",
            "mean_delta",
            "contrast",
            "readability",
            "placement",
            "opacity_consistency",
            "tile_uniformity",
            "regional_coverage",
            "crop_retained",
            "half_jpeg85_strong",
        ]
    )
    lower_is_better: ClassVar[frozenset[str]] = frozenset([])
