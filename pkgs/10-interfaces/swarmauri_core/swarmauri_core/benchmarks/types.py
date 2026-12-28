from abc import ABC, abstractmethod
from swarmauri_core.experiments.types import IExperimentPlan, IExperimentResult
from swarmauri_core.experiments import IExperiment


class IBenchmarkPlan(ABC):
    experiment: IExperiment
    tasks: tuple[IExperimentPlan, ...]

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...


class IBenchmarkReport(ABC):
    results: tuple[IExperimentResult, ...]
    passed: int
    total: int

    @property
    @abstractmethod
    def score(self) -> float: ...

    @abstractmethod
    def to_payload(self) -> dict[str, object]: ...
