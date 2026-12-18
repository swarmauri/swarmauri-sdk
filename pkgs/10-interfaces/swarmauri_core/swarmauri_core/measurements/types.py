"""Stable value types shared by measurements and consumers."""

from dataclasses import dataclass
from collections.abc import Hashable, Iterable, Mapping
from typing import Generic, TypeVar, Protocol, Literal, TYPE_CHECKING


class DataFrame(Protocol):
    @property
    def columns(self) -> object: ...
    def isna(self) -> object: ...


class Series(Protocol):
    def to_list(self) -> list: ...


Dataset = DataFrame | list | dict
Numbers = list[float] | Series
Texts = list[str] | Series
History = Iterable[Mapping[str, bool | None]]
Distribution = Iterable[float]
JointDistribution = Iterable[Distribution]
Labels = Iterable[Hashable]
Rankings = Iterable[tuple[Labels, Labels]]
R = TypeVar("R")


class VectorDistance(Protocol):
    def evaluate(
        self, x: tuple[float, ...], y: tuple[float, ...], /
    ) -> float: ...


@dataclass(frozen=True)
class MeasurementResult(Generic[R]):
    value: R
    unit: str
    measurement: str
    evidence: tuple[str, ...] = ()

    @property
    def status(self) -> Literal["defined", "undefined"]:
        return "undefined" if self.value is None else "defined"


@dataclass(frozen=True)
class ConfusionMatrix:
    true_positive: int
    false_positive: int
    false_negative: int
    true_negative: int | None = None

    def __post_init__(self):
        counts = (self.true_positive, self.false_positive, self.false_negative)
        if self.true_negative is not None:
            counts += (self.true_negative,)
        if any(type(n) is not int or n < 0 for n in counts):
            raise ValueError("Expected nonnegative integer counts")
