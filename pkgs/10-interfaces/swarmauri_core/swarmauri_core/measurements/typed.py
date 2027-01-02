"""Consumer views for scalar observations and pairwise comparisons."""

from typing import Protocol, TypeVar

T = TypeVar("T", contravariant=True)


class ScalarMeasurement(Protocol[T]):
    @property
    def unit(self) -> str: ...
    def calculate(self, subject: T, /) -> float: ...


class Pairwise(Protocol[T]):
    def evaluate(self, left: T, right: T, /) -> float: ...
