from dataclasses import dataclass
from random import Random
from typing import Callable
from swarmauri_core.mutators.IMutator import IMutator
from swarmauri_base.fitness.records import finite
from swarmauri_values.evolution.candidate import (
    Candidate as Candidate,
    Population as Population,
    Text as Text,
    Edit as Edit,
)


@dataclass(frozen=True)
class Option:
    operator: IMutator[Edit, Text]
    text: str = ""
    index: int = 0
    weight: float = 1.0
    failures: int = 0
    wins: int = 0
    trials: int = 0

    def __post_init__(self):
        if (
            not finite(self.weight)
            or self.weight < 0
            or not 0 <= self.wins <= self.trials
            or self.failures < 0
        ):
            raise ValueError("Invalid operator history")


@dataclass(frozen=True)
class Plan:
    parents: tuple[Text, ...]
    options: tuple[Option, ...]
    count: int = 1
    seed: int = 0

    def __post_init__(self):
        Population(self.parents)
        if not self.options or type(self.count) is not int or self.count < 1:
            raise ValueError("Empty plan")


@dataclass(frozen=True)
class Batch:
    children: tuple[Text, ...]
    attempted: int
    invalid: int
    duplicates: int


def vary(
    plan: Plan, choose: Callable[[Random, list[Option], int], list[Option]]
) -> Batch:
    """Apply the allocation policy, validate identities and deduplicate."""
    rng = Random(plan.seed)
    output = []
    attempted = invalid = duplicates = 0
    seen = {c.program for c in plan.parents}
    for parent in plan.parents:
        choices = choose(rng, list(plan.options), plan.count)
        for op in choices:
            attempted += 1
            try:
                child = op.operator.mutate(
                    Edit(parent, op.text, op.index, rng.getrandbits(63))
                )
            except (ValueError, IndexError):
                invalid += 1
                continue
            if child.parents != (parent.id,):
                raise ValueError("Invalid mutation provenance")
            if child.program in seen:
                duplicates += 1
                continue
            seen.add(child.program)
            output.append(child)
    return Batch(tuple(output), attempted, invalid, duplicates)
