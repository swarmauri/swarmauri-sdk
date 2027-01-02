"""Selection contracts use maximized utilities while retaining raw scores."""

from dataclasses import dataclass
from swarmauri_values.evolution.fitness import finite
from swarmauri_values.evolution.population import Scored, validate


@dataclass(frozen=True)
class Selection:
    rows: tuple[Scored, ...]
    count: int = 1
    incumbent: str | None = None
    budget: float | None = None
    seed: int = 0
    tournament: int = 2

    def __post_init__(self):
        validate(self.rows)
        if (
            type(self.count) is not int
            or self.count < 1
            or self.tournament < 1
            or (
                self.budget is not None
                and (not finite(self.budget) or self.budget < 0)
            )
        ):
            raise ValueError("Invalid bounds")
        if self.incumbent is not None and self.incumbent not in {
            r.id for r in self.rows
        }:
            raise ValueError("Unknown incumbent")

    def eligible(self) -> list[Scored]:
        return sorted(
            (
                r
                for r in self.rows
                if r.fitness.feasible
                and (self.budget is None or r.cost <= self.budget)
            ),
            key=lambda x: x.id,
        )


@dataclass(frozen=True)
class Selected:
    ids: tuple[str, ...]
    reason: str

    @property
    def feasible(self) -> bool:
        return bool(self.ids)


def rank(r: Scored):
    return (*(-x for x in r.fitness.utilities), r.cost, r.id)


@dataclass(frozen=True)
class Snapshot:
    members: tuple[Scored, ...] = ()
    history: tuple[tuple[str, ...], ...] = ()


@dataclass(frozen=True)
class ArchiveUpdate:
    prior: Snapshot
    incoming: tuple[Scored, ...]
    capacity: int | None = None

    def merged(self) -> tuple[Scored, ...]:
        rows = {r.id: r for r in self.prior.members}
        for r in self.incoming:
            if r.id in rows and rows[r.id] != r:
                raise ValueError("Conflicting ID")
            rows[r.id] = r
        validate(tuple(rows.values()))
        if self.capacity is not None and self.capacity < 1:
            raise ValueError("Invalid capacity")
        return tuple(rows.values())
