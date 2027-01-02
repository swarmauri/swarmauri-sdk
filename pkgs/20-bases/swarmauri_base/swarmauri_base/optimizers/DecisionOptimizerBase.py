"""Expose typed decisions alongside the existing optimizer API."""

from typing import Any, Generic, Literal, TypeVar
from swarmauri_core.optimizers import IDecisionOptimizer
from swarmauri_base.ComponentBase import ComponentBase
from .OptimizerBase import OptimizerBase

Request = TypeVar("Request")
Decision = TypeVar("Decision")
_UNSET = object()


@ComponentBase.register_model()
class DecisionOptimizerBase(
    OptimizerBase,
    IDecisionOptimizer[Request, Decision],
    Generic[Request, Decision],
):
    """Keep policy-specific constraints inside the typed request."""

    type: Literal["DecisionOptimizerBase"] = "DecisionOptimizerBase"  # type: ignore[assignment]

    def optimize(
        self, candidates: Any = _UNSET, **constraints: Any
    ) -> Decision:
        if candidates is _UNSET:
            candidates = constraints.pop("request", _UNSET)
        if candidates is _UNSET or constraints:
            raise TypeError("Expected one optimization request")
        return self.decide(candidates)
