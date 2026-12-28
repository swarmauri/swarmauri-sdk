from abc import abstractmethod
from .IExperiment import IExperiment
from .types import IExperimentPlan, IHoldoutResult


class IHoldoutExperiment(IExperiment):
    @abstractmethod
    def run(self, plan: IExperimentPlan) -> IHoldoutResult:
        """Report validation separately from selection."""
