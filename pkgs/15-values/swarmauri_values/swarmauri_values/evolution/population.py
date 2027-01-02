"""Scored observations and audit inputs shared across population algorithms."""

from dataclasses import dataclass
from swarmauri_values.evolution.fitness import Fitness, finite


@dataclass(frozen=True)
class Scored:
    id: str
    fitness: Fitness
    cost: float = 0
    parents: tuple[str, ...] = ()
    operator: str = "seed"
    failures: tuple[str, ...] = ()

    def __post_init__(self):
        if (
            not self.id
            or not finite(self.cost)
            or self.cost < 0
            or self.id in self.parents
        ):
            raise ValueError("Invalid scored candidate")


def validate(rows: tuple[Scored, ...]) -> None:
    if (
        not rows
        or len({r.id for r in rows}) != len(rows)
        or any(
            r.fitness.objectives != rows[0].fitness.objectives for r in rows
        )
    ):
        raise ValueError("Duplicate IDs or incompatible objectives")


@dataclass(frozen=True)
class Study:
    rows: tuple[Scored, ...]
    survivors: tuple[str, ...] = ()
    history: tuple[float, ...] = ()
    reference: tuple[float, ...] = ()
    cells: tuple[tuple[frozenset[str], float], ...] = ()
    factors: tuple[str, ...] = ()
    transitions: tuple[tuple[bool, bool], ...] = ()
    target: float | None = None

    def __post_init__(self):
        validate(self.rows)
        if not set(self.survivors) <= {r.id for r in self.rows} or not all(
            map(finite, self.history)
        ):
            raise ValueError("Invalid study")


@dataclass(frozen=True)
class Analysis:
    measures: tuple[tuple[str, float | None], ...]
    members: tuple[str, ...] = ()
