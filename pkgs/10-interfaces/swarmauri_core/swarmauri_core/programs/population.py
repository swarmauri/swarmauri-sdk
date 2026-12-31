from typing import Protocol, TypeVar
from collections.abc import Sequence

T = TypeVar("T", covariant=True)


class ICandidate(Protocol[T]):
    @property
    def id(self) -> str: ...
    @property
    def program(self) -> T: ...
    @property
    def parents(self) -> tuple[str, ...]: ...


class IPopulation(Protocol[T]):
    @property
    def members(self) -> Sequence[ICandidate[T]]: ...
