"""Typed evaluation, independent of legacy state retrieval."""

from collections.abc import Iterable, Sequence
from typing import Protocol, TypeVar, runtime_checkable

X = TypeVar("X", contravariant=True)
Y = TypeVar("Y", contravariant=True)
R = TypeVar("R", covariant=True)


class INullaryMeasurement(Protocol[R]):
    def evaluate(self, /) -> R: ...


class IUnaryMeasurement(Protocol[X, R]):
    def evaluate(self, value: X, /) -> R: ...


class IBinaryMeasurement(Protocol[X, Y, R]):
    def evaluate(self, left: X, right: Y, /) -> R: ...


@runtime_checkable
class IPairwiseMeasurement(IBinaryMeasurement[X, X, R], Protocol[X, R]):
    """Operands share one mathematical domain."""

    def evaluate_many(
        self, xs: Iterable[X], ys: Iterable[X], /
    ) -> Sequence[Sequence[R]]:
        """Return a Cartesian matrix with rows from xs and columns from ys."""
        ...
