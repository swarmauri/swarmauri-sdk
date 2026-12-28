"""Validation shared by scalar measurements. Do not impute missing values."""

from math import isfinite
from numbers import Real
from typing import Iterable


def numbers(
    data: Iterable[Real],
    *,
    low: float | None = None,
    high: float | None = None,
) -> list[float]:
    values = list(data)
    if not values:
        raise ValueError("Empty population")
    for x in values:
        if (
            isinstance(x, bool)
            or not isinstance(x, Real)
            or not isfinite(x)
            or (low is not None and x < low)
            or (high is not None and x > high)
        ):
            raise ValueError("Expected finite values within the metric domain")
    return [float(v) for v in values]


def flags(data: Iterable[bool]) -> list[bool]:
    values = list(data)
    if not values or any(type(v) is not bool for v in values):
        raise ValueError("Expected nonempty boolean observations")
    return values


def trials(
    data: Iterable[tuple[bytes, bytes | None]],
) -> list[tuple[bytes, bytes | None]]:
    rows = list(data)
    if not rows:
        raise ValueError("Empty population")
    for expected, found in rows:
        if not isinstance(expected, bytes) or not expected:
            raise ValueError("Expected a nonempty reference payload")
        if found is not None and not isinstance(found, bytes):
            raise TypeError("Expected bytes or None")
    return rows


def counts(hits: int, total: int) -> tuple[int, int]:
    if (
        type(hits) is not int
        or type(total) is not int
        or not 0 <= hits <= total
        or not total
    ):
        raise ValueError("Invalid population counts")
    return hits, total


def rgb_pair(data):
    a, b = data
    if (
        a.mode != "RGB"
        or b.mode != "RGB"
        or a.size != b.size
        or min(a.size) < 1
    ):
        raise ValueError("Expected equally sized RGB images")
    return a, b
