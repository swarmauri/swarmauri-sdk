"""Shared operations for providers and compatibility adapters."""

from collections.abc import Set
from fractions import Fraction
from math import fsum, isfinite
from numbers import Integral

from typing import Generic, TypeVar
from swarmauri_base.ComponentBase import ComponentBase
from .PairwiseMeasurementBase import PairwiseMeasurementMixin

_T = TypeVar("_T")


class _MeasurementComponent(ComponentBase, Generic[_T]):
    """Keep BaseModel ahead of Generic in the measurement MRO."""


def _coordinate(value):
    # Widen signed and unsigned integers before subtracting.
    if isinstance(value, Integral):
        return int(value)
    if not isfinite(value):
        raise ValueError("Expected finite coordinates")
    return float(value)


def coordinates(left, right):
    if len(left) != len(right):
        raise ValueError("Vectors must have the same dimensionality.")
    for a, b in zip(left, right):
        yield _coordinate(a), _coordinate(b)


def coordinate_delta(a, b):
    """Subtract normalized coordinates without rounding integer operands."""
    # Mixed subtraction implicitly rounds the integer to binary64 too.
    if type(a) is not type(b) and max(abs(a), abs(b)) >= 2**53:
        return float(Fraction(a) - Fraction(b))
    return a - b


def _difference(a, b):
    return float(abs(coordinate_delta(a, b)))


def canberra(left, right):
    def term(a, b):
        scale = max(abs(a), abs(b))
        if not scale:
            return 0.0
        if (a < 0) != (b < 0):
            return 1.0
        return (_difference(a, b) / scale) / (abs(a) / scale + abs(b) / scale)

    return fsum(term(a, b) for a, b in coordinates(left, right))


def chi_squared(left, right):
    def term(a, b):
        if min(a, b) < 0:
            raise ValueError("Expected finite nonnegative coordinates")
        scale = max(a, b)
        if not scale:
            return 0.0
        delta = _difference(a, b)
        return (0.5 * delta) * (delta / scale) / (a / scale + b / scale)

    return fsum(term(a, b) for a, b in coordinates(left, right))


def squared_euclidean(left, right):
    return fsum(_difference(a, b) ** 2 for a, b in coordinates(left, right))


def _sets(left, right):
    if not isinstance(left, Set) or not isinstance(right, Set):
        raise TypeError("Expected finite sets")


def jaccard(left, right):
    _sets(left, right)
    size = len(left | right)
    return len(left ^ right) / size if size else 0.0


def sorensen_dice(left, right):
    _sets(left, right)
    size = len(left) + len(right)
    return len(left ^ right) / size if size else 0.0


class DistanceCompatibilityMixin(PairwiseMeasurementMixin):
    """Compatibility for distance-based providers and their callers."""

    def __init_subclass__(cls, **kwargs):
        # Existing providers implement distance, sometimes with a custom
        # batch shape. Only adapt the scalar operation to the new contract.
        if "distance" in vars(cls) and "evaluate" not in vars(cls):
            cls.evaluate = cls.distance
        super().__init_subclass__(**kwargs)

    def distance(self, x, y):
        return self.evaluate(x, y)

    def distances(self, x, y):
        return self.evaluate_many(x, y)


class LegacyPairwiseOperationsMixin(DistanceCompatibilityMixin):
    """Keep old class(Operations, MetricBase) declarations C3-compatible."""


DistanceCompatibility = DistanceCompatibilityMixin
PairwiseOperations = LegacyPairwiseOperationsMixin


def levenshtein(x, y):
    """Unit-cost edits with one row of working storage per prefix."""
    if not isinstance(x, str) or not isinstance(y, str):
        raise TypeError(f"Inputs must be strings, got {type(x)} and {type(y)}")
    if len(y) > len(x):
        x, y = y, x
    row = list(range(len(y) + 1))
    for i, a in enumerate(x, 1):
        current = [i]
        for j, b in enumerate(y, 1):
            current.append(
                min(current[-1] + 1, row[j] + 1, row[j - 1] + (a != b))
            )
        row = current
    return row[-1]


def lp(x, y, p):
    if not isfinite(p) or p < 1:
        raise ValueError("Expected finite p >= 1")
    differences = [_difference(a, b) for a, b in coordinates(x, y)]
    scale = max(differences, default=0.0)
    if not isfinite(scale):
        raise OverflowError("Difference exceeds floating point range")
    return (
        scale * fsum((u / scale) ** p for u in differences) ** (1 / p)
        if scale
        else 0.0
    )


def supremum(x, y):
    return max((_difference(a, b) for a, b in coordinates(x, y)), default=0.0)


def cosine(x, y):
    from math import hypot

    pairs = list(coordinates(x, y))
    a = hypot(*(u for u, _ in pairs))
    b = hypot(*(v for _, v in pairs))
    if a == 0 or b == 0:
        raise ValueError("Cosine similarity is undefined for zero vectors")
    if not isfinite(a) or not isfinite(b):
        raise OverflowError("Norm exceeds floating point range")
    if all(u == v for u, v in pairs):
        return 1.0
    return max(-1.0, min(1.0, fsum((u / a) * (v / b) for u, v in pairs)))


def central_angle(lat1, lon1, lat2, lon2):
    from math import atan2, cos, radians, sin, sqrt

    delta_lon = abs(lon1 - lon2)
    if delta_lon > 180:
        delta_lon = 360 - delta_lon
    cos_x = 0.0 if abs(lat1) == 90 else cos(radians(lat1))
    cos_y = 0.0 if abs(lat2) == 90 else cos(radians(lat2))
    cosine_product = cos_x * cos_y
    a = sin(radians(lat1 - lat2) / 2) ** 2
    a += cosine_product * sin(radians(delta_lon) / 2) ** 2
    if a <= 0.5:
        complement = 1 - a
    else:
        # The haversine to the antipode equals 1 - a without cancellation.
        complement = sin(radians(lat1 + lat2) / 2) ** 2
        complement += cosine_product * sin(radians(180 - delta_lon) / 2) ** 2

    return 2 * atan2(sqrt(a), sqrt(complement))


def probability_affinity(p, q):
    """Root-vector inner product after validation by the public adapter."""
    from math import sqrt

    pairs = list(coordinates(p, q))
    if any(min(a, b) < 0 for a, b in pairs):
        raise ValueError("Expected nonnegative probabilities")
    mass = sqrt(fsum(a for a, b in pairs)) * sqrt(fsum(b for a, b in pairs))
    if not mass:
        raise ValueError("Expected positive probability mass")
    return min(1.0, fsum(sqrt(a) * sqrt(b) for a, b in pairs) / mass)
