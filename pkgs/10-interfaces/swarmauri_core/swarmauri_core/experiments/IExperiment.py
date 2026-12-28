from abc import ABC, abstractmethod
from .types import IExperimentPlan, IExperimentResult


class IExperiment(ABC):
    @abstractmethod
    def run(self, plan: IExperimentPlan) -> IExperimentResult:
        pass
