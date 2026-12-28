from abc import abstractmethod
from .IExperiment import IExperiment
from .types import ExperimentPlan, HoldoutResult


class IHoldoutExperiment(IExperiment):
    @abstractmethod
    def run(self, plan: ExperimentPlan) -> HoldoutResult:
        """Report validation separately from selection."""
