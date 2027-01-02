from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.ThresholdEvaluatorBase import (
    ThresholdEvaluatorBase,
)


@ComponentBase.register_type(
    StructuredEvaluatorBase, "WatermarkFidelityEvaluator"
)
class WatermarkFidelityEvaluator(ThresholdEvaluatorBase):
    """Evaluate the fidelity criteria selected by the caller."""

    type: Literal["WatermarkFidelityEvaluator"] = "WatermarkFidelityEvaluator"
    dimension: ClassVar[str] = "fidelity"
    metrics: ClassVar[frozenset[str]] = frozenset(
        ["psnr", "ssim", "ms_ssim", "lpips", "delta_e"]
    )
    lower_is_better: ClassVar[frozenset[str]] = frozenset(["lpips", "delta_e"])
    thresholds: dict[str, float] = {"psnr": 40, "ssim": 0.98}
