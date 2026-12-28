from dataclasses import dataclass
from swarmauri_core.experiments.types import ExperimentPlan, ExperimentResult
from swarmauri_core.experiments import IExperiment


@dataclass(frozen=True)
class BenchmarkPlan:
    experiment: IExperiment
    tasks: tuple[ExperimentPlan, ...]

    def __post_init__(self):
        if not self.tasks:
            raise ValueError("Empty benchmark")


@dataclass(frozen=True)
class BenchmarkReport:
    results: tuple[ExperimentResult, ...]
    passed: int
    total: int

    @property
    def score(self) -> float:
        return self.passed / self.total
