"""Stable value types shared by measurements and consumers."""

from abc import ABC, abstractmethod
from typing import Literal


from collections.abc import Hashable, Iterable, Mapping
from typing import Generic, TypeVar, Protocol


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


class IMeasurementResult(ABC, Generic[R]):
    value: R
    unit: str
    measurement: str
    evidence: tuple[str, ...]

    @property
    @abstractmethod
    def status(self) -> Literal["defined", "undefined"]: ...

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class IConfusionMatrix(ABC):
    true_positive: int
    false_positive: int
    false_negative: int
    true_negative: int | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


# Immutable operands can be reused across Cartesian rows.
BinaryVector = tuple[bool, ...]
RealVector = tuple[float, ...]
ProbabilityVector = tuple[float, ...]
EvaluationProfile = Mapping[str, float | None]


class IObservation(ABC):
    expected: bool
    observed: bool | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...
