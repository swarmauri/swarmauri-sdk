from abc import abstractmethod
from .IExperiment import IExperiment
from .types import ExperimentPlan, ExperimentResult


class IControlledExperiment(IExperiment):
    @abstractmethod
    def run(self, plan: ExperimentPlan) -> ExperimentResult:
        """Reject differing or changing experimental conditions."""
