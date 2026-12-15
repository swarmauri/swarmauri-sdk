"""Reusable transformations and validation for pairwise measurements."""

from math import fsum, isclose, isfinite, inf
from swarmauri_core.divergences import IBregmanDivergence, IFDivergence


class DivergenceMixin:
    def reverse_divergence(self, x, y):
        return self.distance(y, x)

    def divergences(self, xs, ys):
        return self.distances(xs, ys)


class SymmetrizationMixin:
    def symmetric_divergence(self, x, y):
        """Arithmetic mean of both directions, preserving the original operation."""
        return self.distance(x, y) / 2 + self.distance(y, x) / 2


class ProbabilityValidationMixin:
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


class FDivergenceMixin(ProbabilityValidationMixin, IFDivergence):
    """Sum q_i f(p_i/q_i) for convex f with f(1)=0 and infinite recession slope."""

    def term(self, a, b):
        return b * self.generator(a / b)

    def distance(self, x, y):
        p, q = self.probabilities(x, y)
        return max(
            fsum(
                self.term(a, b) if b else (inf if a else 0.0)
                for a, b in zip(p, q)
            ),
            0.0,
        )


class BregmanDivergenceMixin(IBregmanDivergence):
    """Use a differentiable strictly convex potential on a convex domain."""

    def distance(self, x, y):
        x, y = tuple(x), tuple(y)
        if len(x) != len(y) or any(not isfinite(v) for v in (*x, *y)):
            raise ValueError("Expected aligned finite coordinates")
        correction = fsum(
            g * (a - b) for g, a, b in zip(self.gradient(y), x, y, strict=True)
        )
        result = fsum((self.potential(x), -self.potential(y), -correction))
        if not isfinite(result) or result < -1e-12:
            raise ValueError("Invalid potential or gradient")
        return max(result, 0.0)
