from abc import ABC, abstractmethod
from .types import BenchmarkPlan, BenchmarkReport


class IBenchmark(ABC):
    @abstractmethod
    def run(self, plan: BenchmarkPlan) -> BenchmarkReport:
        pass
