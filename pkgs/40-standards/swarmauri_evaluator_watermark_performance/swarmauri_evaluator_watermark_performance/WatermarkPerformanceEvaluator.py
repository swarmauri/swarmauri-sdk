from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.ThresholdEvaluatorBase import (
    ThresholdEvaluatorBase,
)


@ComponentBase.register_type(
    StructuredEvaluatorBase, "WatermarkPerformanceEvaluator"
)
class WatermarkPerformanceEvaluator(ThresholdEvaluatorBase):
    """Evaluate the performance criteria selected by the caller."""

    type: Literal["WatermarkPerformanceEvaluator"] = (
        "WatermarkPerformanceEvaluator"
    )
    dimension: ClassVar[str] = "performance"
    metrics: ClassVar[frozenset[str]] = frozenset(
        [
            "embedding_ms",
            "extraction_ms",
            "render_ms",
            "latency_ms",
            "throughput",
            "peak_bytes",
        ]
    )
    lower_is_better: ClassVar[frozenset[str]] = frozenset(
        [
            "embedding_ms",
            "extraction_ms",
            "render_ms",
            "latency_ms",
            "peak_bytes",
        ]
    )
