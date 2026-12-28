"""Reusable transformations and validation for pairwise measurements."""

from math import fsum, isclose, isfinite, inf
from abc import abstractmethod

from swarmauri_core.axioms import IDivergence
from swarmauri_core.divergences.IProbabilityDivergence import (
    IProbabilityDivergence,
)


class ProbabilityValidationMixin(IProbabilityDivergence):
    """Validate operands for providers comparing probability vectors."""

    @staticmethod
    def probabilities(x, y):
        """Require aligned distributions without silently rescaling counts."""
        p, q = tuple(x), tuple(y)
        if len(p) != len(q):
            raise ValueError("Expected matching support dimensions")
        for values in (p, q):
            if any(
                not isfinite(v) or v < 0 or v > 1 for v in values
            ) or not isclose(fsum(values), 1, rel_tol=1e-12):
                raise ValueError(
                    "Expected nonnegative probabilities summing to one"
                )
        return p, q


class FDivergenceMixin(ProbabilityValidationMixin):
    """Sum q_i f(p_i/q_i) for convex f with f(1)=0 and infinite slope
    at infinity.
    """

    @abstractmethod
    def _generator(self, ratio):
        """Evaluate the convex generator at a density ratio."""

    def _term(self, a, b):
        return b * self._generator(a / b)

    def evaluate(self, x, y):
        p, q = self.probabilities(x, y)
        return max(
            fsum(
                self._term(a, b) if b else (inf if a else 0.0)
                for a, b in zip(p, q)
            ),
            0.0,
        )


class BregmanDivergenceMixin(IDivergence):
    """Use a differentiable strictly convex potential on a convex domain."""

    @abstractmethod
    def _potential(self, x):
        """Evaluate the strictly convex potential."""

    @abstractmethod
    def _gradient(self, x):
        """Evaluate the gradient of the potential."""

    def evaluate(self, x, y):
        x, y = tuple(x), tuple(y)
        if len(x) != len(y) or any(not isfinite(v) for v in (*x, *y)):
            raise ValueError("Expected aligned finite coordinates")
        correction = fsum(
            g * (a - b)
            for g, a, b in zip(self._gradient(y), x, y, strict=True)
        )
        result = fsum((self._potential(x), -self._potential(y), -correction))
        if not isfinite(result) or result < -1e-12:
            raise ValueError("Invalid potential or gradient")
        return max(result, 0.0)
