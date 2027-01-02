"""One decision schema for population algorithms over scored candidates."""

from dataclasses import dataclass
from swarmauri_values.evolution.population import Scored, validate, Analysis
from swarmauri_values.evolution.selection import Selection, Snapshot
from swarmauri_values.evolution.fitness import finite


@dataclass(frozen=True)
class OptimizationContext:
    population: tuple[Scored, ...]
    offspring: tuple[Scored, ...] = ()
    size: int = 1
    seed: int = 0
    generation: int = 0
    budget: float | None = None
    archive: Snapshot = Snapshot()
    analyses: tuple[Analysis, ...] = ()
    mutation_rate: float = 1.0
    crossover_rate: float = 0.5

    def __post_init__(self):
        validate(self.population)
        self.selection()
        if self.generation < 0 or not all(
            finite(x) and 0 <= x <= 1
            for x in (self.mutation_rate, self.crossover_rate)
        ):
            raise ValueError("Invalid generation or probability")
        if any(
            r.fitness.objectives != self.population[0].fitness.objectives
            for r in self.archive.members
        ):
            raise ValueError("Mismatched archive")

    def selection(self) -> Selection:
        return Selection(
            self.population + self.offspring,
            self.size,
            budget=self.budget,
            seed=self.seed,
        )


@dataclass(frozen=True)
class OptimizationDecision:
    survivors: tuple[str, ...]
    parents: tuple[str, ...]
    reason: str
    pairs: tuple[tuple[str, str], ...] = ()
    mutation_rate: float = 1.0
    generation: int = 0
