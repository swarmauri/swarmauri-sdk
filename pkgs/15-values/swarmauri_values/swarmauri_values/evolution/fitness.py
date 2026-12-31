"""Portable named objectives. Raw values retain their original units."""

from dataclasses import dataclass
from typing import Literal
from math import isfinite
from swarmauri_core.evaluator_results import IEvaluationResult


def finite(value: float) -> bool:
    return type(value) in (int, float) and isfinite(value)


@dataclass(frozen=True)
class Objective:
    name: str
    unit: str
    direction: Literal["max", "min"] = "max"
    limit: float | None = None

    def __post_init__(self):
        if (
            not self.name.strip()
            or not self.unit.strip()
            or self.direction not in ("min", "max")
            or (self.limit is not None and not finite(self.limit))
        ):
            raise ValueError("Invalid objective")


@dataclass(frozen=True)
class Fitness:
    objectives: tuple[Objective, ...]
    values: tuple[float, ...]
    eligible: bool = True

    def __post_init__(self):
        if (
            not isinstance(self.objectives, tuple)
            or not isinstance(self.values, tuple)
            or not self.objectives
            or len(self.objectives) != len(self.values)
            or len({o.name for o in self.objectives}) != len(self.values)
            or not all(finite(v) for v in self.values)
            or type(self.eligible) is not bool
        ):
            raise ValueError("Require unique, aligned finite objectives")

    @property
    def utilities(self) -> tuple[float, ...]:
        return tuple(
            v if o.direction == "max" else -v
            for o, v in zip(self.objectives, self.values)
        )

    @property
    def feasible(self) -> bool:
        return self.eligible and all(
            o.limit is None
            or (v >= o.limit if o.direction == "max" else v <= o.limit)
            for o, v in zip(self.objectives, self.values)
        )

    @classmethod
    def from_results(
        cls,
        objectives: tuple[Objective, ...],
        reports: tuple[IEvaluationResult, ...],
    ) -> "Fitness":
        values: dict[str, float] = {}
        units: dict[str, str] = {}
        if (
            not reports
            or len(
                {
                    (r.context.subject.id, r.context.subject.revision)
                    for r in reports
                }
            )
            != 1
        ):
            raise ValueError("Mismatched subjects")
        for report in reports:
            if (
                values.keys() & report.measurements.keys()
                or report.measurements.keys() != report.units.keys()
            ):
                raise ValueError("Ambiguous evidence")
            values.update(report.measurements)
            units.update(report.units)
        if any(units.get(o.name) != o.unit for o in objectives):
            raise ValueError("Missing observation or incompatible unit")
        return cls(
            objectives,
            tuple(values[o.name] for o in objectives),
            all(r.verdict == "ready" for r in reports),
        )
