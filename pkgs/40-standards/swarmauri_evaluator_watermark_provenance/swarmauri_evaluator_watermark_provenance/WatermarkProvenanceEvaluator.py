from typing import Literal, ClassVar
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.evaluators.ThresholdEvaluatorBase import (
    ThresholdEvaluatorBase,
)


@ComponentBase.register_type(
    StructuredEvaluatorBase, "WatermarkProvenanceEvaluator"
)
class WatermarkProvenanceEvaluator(ThresholdEvaluatorBase):
    """Evaluate the provenance criteria selected by the caller."""

    type: Literal["WatermarkProvenanceEvaluator"] = (
        "WatermarkProvenanceEvaluator"
    )
    dimension: ClassVar[str] = "provenance"
    metrics: ClassVar[frozenset[str]] = frozenset(
        ["signature_verification", "tamper_detection", "issuer_verification"]
    )
    lower_is_better: ClassVar[frozenset[str]] = frozenset([])
    thresholds: dict[str, float] = {
        "signature_verification": 1.0,
        "tamper_detection": 1.0,
        "issuer_verification": 1.0,
    }
