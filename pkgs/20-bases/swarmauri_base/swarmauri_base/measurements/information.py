"""Discrete probability operations with explicit information units."""

from math import isfinite, fsum, isclose, log


def probabilities(values):
    p = tuple(values)
    if (
        not p
        or any(not isfinite(v) or not 0 <= v <= 1 for v in p)
        or not isclose(fsum(p), 1, rel_tol=1e-12)
    ):
        raise ValueError("Expected a finite probability vector summing to one")
    return p


def entropy(values, base=2):
    if not isfinite(base) or base <= 1:
        raise ValueError("Expected a logarithm base greater than one")
    return fsum(-p * log(p, base) for p in probabilities(values) if p)


def joint(rows):
    rows = tuple(tuple(row) for row in rows)
    probabilities(v for row in rows for v in row)
    return tuple(zip(*rows, strict=True))
