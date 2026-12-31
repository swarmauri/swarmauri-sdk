from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from dataclasses import dataclass
from math import exp, fsum, log, log1p, lgamma
from swarmauri_base.measurements.observations import flags


@dataclass(frozen=True)
class Decision:
    status: str
    n: int
    wins: int
    losses: int
    difference: float
    lower: float
    upper: float
    margin: float
    confidence: float


def upper_limit(k, n, alpha):
    """Invert P(X <= k) = alpha for a binomial proportion."""
    if k == n:
        return 1.0
    if k == 0:
        return 1 - alpha ** (1 / n)
    coeff = [
        lgamma(n + 1) - lgamma(j + 1) - lgamma(n - j + 1) for j in range(k + 1)
    ]
    low, high = 0.0, 1.0
    for _ in range(52):
        p = (low + high) / 2
        a, b = log(p), log1p(-p)
        cdf = fsum(exp(c + j * a + (n - j) * b) for j, c in enumerate(coeff))
        if cdf > alpha:
            low = p
        else:
            high = p
    return high


@ComponentBase.register_type(
    StructuredEvaluatorBase, "NoninferiorityEvaluator"
)
class NoninferiorityEvaluator(StructuredEvaluatorBase):
    """Test paired binary outcomes against a loss margin."""

    type: Literal["NoninferiorityEvaluator"] = "NoninferiorityEvaluator"

    def evaluate(self, subject, *, margin, confidence=0.95):
        if (
            type(margin) not in (float, int)
            or not 0 <= margin < 1
            or type(confidence) not in (float, int)
            or not 0.5 < confidence < 1
        ):
            raise ValueError("Invalid absolute margin or confidence")
        if not subject:
            raise ValueError("No pairs")
        pairs = tuple(subject.values())
        flags(x for a, b in pairs for x in (a, b))
        n = len(pairs)
        wins = sum(b and not a for a, b in pairs)
        losses = sum(a and not b for a, b in pairs)
        alpha = (1 - confidence) / 2

        def lower(w, lost):
            return (
                1 - upper_limit(n - w, n, alpha) - upper_limit(lost, n, alpha)
            )

        lo, hi = lower(wins, losses), -lower(losses, wins)
        status = (
            "pass"
            if lo > -margin
            else "fail"
            if hi < -margin
            else "inconclusive"
        )
        return Decision(
            status,
            n,
            wins,
            losses,
            (wins - losses) / n,
            lo,
            hi,
            margin,
            confidence,
        )
