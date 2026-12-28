"""Pair an observed value with its evidence."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluator_results import EvaluationObservationBase
from .Evidence import Evidence


@ComponentBase.register_type(
    EvaluationObservationBase, "EvaluationObservation"
)
class EvaluationObservation(EvaluationObservationBase):
    """Pair an observed value with its evidence."""

    type: Literal["EvaluationObservation"] = "EvaluationObservation"
    evidence: Evidence
