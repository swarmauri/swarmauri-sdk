from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.ThresholdEvaluatorBase import (
    ThresholdEvaluatorBase,
)


@ComponentBase.register_type(
    StructuredEvaluatorBase, "WatermarkRobustnessEvaluator"
)
class WatermarkRobustnessEvaluator(ThresholdEvaluatorBase):
    """Evaluate the robustness criteria selected by the caller."""

    type: Literal["WatermarkRobustnessEvaluator"] = (
        "WatermarkRobustnessEvaluator"
    )
    dimension: ClassVar[str] = "robustness"
    metrics: ClassVar[frozenset[str]] = frozenset(
        [
            "original",
            "metadata",
            "png",
            "jpeg85",
            "jpeg70",
            "half",
            "three_quarters",
            "rotate90",
            "mirror",
            "crop75",
            "offset75",
            "unaligned75",
            "vertical75",
            "half_jpeg85",
            "crop75_jpeg70",
            "rotate90_jpeg85",
            "rotate90_half_jpeg85",
            "crop75_resize75_jpeg85",
            "rotate5_jpeg85",
            "blur_jpeg85",
            "perspective_jpeg85",
            "screenshot_jpeg85",
            "rotation_screenshot_jpeg85",
            "blur_screenshot_jpeg85",
            "browser_screenshot",
            "screenshot",
            "rotation",
            "blur",
            "noise",
            "perspective",
            "recovery",
            "bit_error_rate",
            "symbol_error_rate",
            "error_correction_rate",
            "maximum_payload",
            "bits_per_pixel",
            "repeatability",
            "cross_platform",
        ]
    )
    lower_is_better: ClassVar[frozenset[str]] = frozenset(
        ["bit_error_rate", "symbol_error_rate"]
    )
    thresholds: dict[str, float] = {"recovery": 0.95}
