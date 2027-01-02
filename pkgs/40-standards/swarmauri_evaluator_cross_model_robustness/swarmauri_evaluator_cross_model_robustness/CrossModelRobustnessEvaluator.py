from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from math import isfinite
from dataclasses import dataclass


@dataclass(frozen=True)
class Robustness:
    minimum: float
    worst_change: float
    regressions: tuple


@ComponentBase.register_type(
    StructuredEvaluatorBase, "CrossModelRobustnessEvaluator"
)
class CrossModelRobustnessEvaluator(StructuredEvaluatorBase):
    """Report minimum score and regressions across models."""

    type: Literal["CrossModelRobustnessEvaluator"] = (
        "CrossModelRobustnessEvaluator"
    )

    def evaluate(self, subject, *, baseline, tolerance=0.0) -> Robustness:
        if (
            not subject
            or set(subject) != set(baseline)
            or any(
                type(v) not in (int, float) or not isfinite(v)
                for v in [*subject.values(), *baseline.values(), tolerance]
            )
            or tolerance < 0
        ):
            raise ValueError(
                "Expected matched finite scores and nonnegative tolerance"
            )
        changes = {k: v - baseline[k] for k, v in subject.items()}
        return Robustness(
            min(subject.values()),
            min(changes.values()),
            tuple(k for k, v in changes.items() if v < -tolerance),
        )
