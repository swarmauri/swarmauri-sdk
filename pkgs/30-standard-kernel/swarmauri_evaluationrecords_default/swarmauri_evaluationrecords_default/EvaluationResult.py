"""Preserve nested results and their coverage, measurements and verdict."""

from typing import Literal, Self
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluator_results import EvaluationResultBase
from .EvaluationContext import EvaluationContext
from .CheckResult import CheckResult


@ComponentBase.register_type(EvaluationResultBase, "EvaluationResult")
class EvaluationResult(EvaluationResultBase):
    """Preserve nested results and their coverage, measurements and verdict."""

    type: Literal["EvaluationResult"] = "EvaluationResult"
    context: EvaluationContext
    children: tuple[CheckResult | Self, ...]
