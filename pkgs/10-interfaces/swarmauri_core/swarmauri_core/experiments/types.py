"""An experiment evaluates immutable candidate identifiers on aligned checks."""

from dataclasses import dataclass
from collections.abc import Callable, Mapping

Checks = Mapping[str, bool]


@dataclass(frozen=True)
class ExperimentPlan:
    candidates: tuple[str, ...]
    evaluate: Callable[[str], Checks]
    reconcile: Callable[[Mapping[str, Checks]], str] | None = None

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
