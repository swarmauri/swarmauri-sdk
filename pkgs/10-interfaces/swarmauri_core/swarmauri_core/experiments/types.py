"""Evaluate candidate identifiers on aligned checks."""

from abc import ABC, abstractmethod


from collections.abc import Callable, Mapping

Checks = Mapping[str, bool]


class IExperimentPlan(ABC):
    candidates: tuple[str, ...]
    evaluate: Callable[[str], Checks]
    reconcile: Callable[[Mapping[str, Checks]], str] | None
    conditions: Callable[[str], Mapping[str, str]] | None
    holdout: Callable[[str], Checks] | None

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class IExperimentResult(ABC):
    observations: Mapping[str, Checks]
    selected: str

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class IHoldoutResult(IExperimentResult):
    observations: Mapping[str, Checks]
    selected: str
    validation: Checks

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...
