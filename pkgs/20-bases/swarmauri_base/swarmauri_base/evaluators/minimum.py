"""Common threshold for numeric compatibility evaluators."""

from math import isfinite
from collections.abc import Callable


def check_minimum(
    calculate: Callable[..., float], subject: tuple, minimum: float
) -> tuple[float, bool]:
    if (
        type(minimum) not in (float, int)
        or not isfinite(minimum)
        or minimum < 0
    ):
        raise ValueError("Invalid minimum")
    score = calculate(*subject)
    if not isfinite(score):
        raise ValueError("Incomplete score")
    return score, score >= minimum
