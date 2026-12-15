"""Typed evaluation, independent of legacy state retrieval."""

from typing import Protocol, TypeVar

X = TypeVar("X", contravariant=True)
Y = TypeVar("Y", contravariant=True)
R = TypeVar("R", covariant=True)


class INullaryMeasurement(Protocol[R]):
    def evaluate(self, /) -> R: ...


class IUnaryMeasurement(Protocol[X, R]):
    def evaluate(self, value: X, /) -> R: ...


class IBinaryMeasurement(Protocol[X, Y, R]):
    def evaluate(self, left: X, right: Y, /) -> R: ...


class IPairwiseMeasurement(IBinaryMeasurement[X, X, R], Protocol[X, R]):
    """Operands share one mathematical domain."""
