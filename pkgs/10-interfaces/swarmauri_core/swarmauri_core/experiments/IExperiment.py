from abc import ABC, abstractmethod
from .types import ExperimentPlan, ExperimentResult


class IExperiment(ABC):
    @abstractmethod
    def run(self, plan: ExperimentPlan) -> ExperimentResult:
        pass
