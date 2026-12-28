from abc import ABC, abstractmethod
from .types import IBenchmarkPlan, IBenchmarkReport


class IBenchmark(ABC):
    @abstractmethod
    def run(self, plan: IBenchmarkPlan) -> IBenchmarkReport:
        pass
