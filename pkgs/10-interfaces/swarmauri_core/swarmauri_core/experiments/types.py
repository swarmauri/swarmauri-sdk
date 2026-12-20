"""Evaluate candidate identifiers on aligned checks."""

from dataclasses import dataclass
from collections.abc import Callable, Mapping

Checks = Mapping[str, bool]


@dataclass(frozen=True)
class ExperimentPlan:
    candidates: tuple[str, ...]
    evaluate: Callable[[str], Checks]
    reconcile: Callable[[Mapping[str, Checks]], str] | None = None
    conditions: Callable[[str], Mapping[str, str]] | None = None
    holdout: Callable[[str], Checks] | None = None

    def __post_init__(self):
        if (
            not self.candidates
            or not all(self.candidates)
            or len(set(self.candidates)) != len(self.candidates)
        ):
            raise ValueError("Require distinct nonempty candidates")


@dataclass(frozen=True)
class ExperimentResult:
    observations: Mapping[str, Checks]
    selected: str

    def __post_init__(self):
        if self.selected not in self.observations:
            raise ValueError("Unknown selection")
        required = self.observations[self.selected].keys()
        if not required or any(
            row.keys() != required
            or any(type(x) is not bool for x in row.values())
            for row in self.observations.values()
        ):
            raise ValueError("Expected aligned explicit binary outcomes")


@dataclass(frozen=True)
class HoldoutResult(ExperimentResult):
    """Held-out outcomes never participate in development selection."""

    validation: Checks

    def __post_init__(self):
        super().__post_init__()
        if not self.validation or any(
            type(v) is not bool for v in self.validation.values()
        ):
            raise ValueError("Require explicit holdout outcomes")
        if self.validation.keys() & self.observations[self.selected].keys():
            raise ValueError("Development and validation checks overlap")
