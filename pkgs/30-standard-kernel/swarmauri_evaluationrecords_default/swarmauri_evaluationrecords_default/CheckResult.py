"""Record the outcome of a single criterion."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluator_results import CheckResultBase
from .Expectation import Expectation
from .EvaluationObservation import EvaluationObservation
from .Finding import Finding


@ComponentBase.register_type(CheckResultBase, "CheckResult")
class CheckResult(CheckResultBase):
    """Record the outcome of a single criterion."""

    type: Literal["CheckResult"] = "CheckResult"
    criterion: Expectation
    observation: EvaluationObservation
    finding: Finding | None = None
