"""Termination works on a maximized utility trace, including baseline."""

from dataclasses import dataclass
from swarmauri_base.fitness.records import finite


@dataclass(frozen=True)
class Progress:
    generation: int
    evaluations: int
    history: tuple[float, ...]
    limit: int = 20
    budget: int = 1000
    target: float = 1
    tolerance: float = 0
    window: int = 3
    checks: tuple[bool, ...] = ()
    require_all: bool = False

    def __post_init__(self):
        if (
            min(self.generation, self.evaluations, self.limit, self.budget) < 0
            or self.window < 2
            or self.tolerance < 0
            or not all(
                map(finite, (*self.history, self.target, self.tolerance))
            )
            or any(type(v) is not bool for v in self.checks)
        ):
            raise ValueError("Invalid stopping parameters")
