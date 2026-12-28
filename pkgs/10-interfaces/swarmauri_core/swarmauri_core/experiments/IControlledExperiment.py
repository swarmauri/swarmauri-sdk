from abc import abstractmethod
from .IExperiment import IExperiment
from .types import IExperimentPlan, IExperimentResult


class IControlledExperiment(IExperiment):
    @abstractmethod
    def run(self, plan: IExperimentPlan) -> IExperimentResult:
        """Reject differing or changing experimental conditions."""
