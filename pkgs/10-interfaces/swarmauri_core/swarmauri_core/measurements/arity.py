"""Typed evaluation, independent of legacy state retrieval."""

from collections.abc import Iterable, Sequence
from typing import Generic, TypeVar
from abc import abstractmethod

from .IMeasurement import IMeasurement

X = TypeVar("X", contravariant=True)
Y = TypeVar("Y", contravariant=True)
R = TypeVar("R", covariant=True)


class INullaryMeasurement(IMeasurement, Generic[R]):
    @abstractmethod
    def evaluate(self, /) -> R: ...


class IUnaryMeasurement(IMeasurement, Generic[X, R]):
    @abstractmethod
    def evaluate(self, value: X, /) -> R: ...


class IBinaryMeasurement(IMeasurement, Generic[X, Y, R]):
    @abstractmethod
    def evaluate(self, left: X, right: Y, /) -> R: ...


class IPairwiseMeasurement(IBinaryMeasurement[X, X, R], Generic[X, R]):
    """Operands share one mathematical domain."""

    @abstractmethod
    def evaluate_many(
        self, xs: Iterable[X], ys: Iterable[X], /
    ) -> Sequence[Sequence[R]]:
        """Return a Cartesian matrix with rows from xs and columns from ys."""
        ...

    @classmethod
    def __subclasshook__(cls, candidate):
        # Preserve structural recognition of legacy pairwise implementations.
        if cls is IPairwiseMeasurement and all(
            callable(getattr(candidate, name, None))
            for name in ("evaluate", "evaluate_many")
        ):
            return True
        return NotImplemented
