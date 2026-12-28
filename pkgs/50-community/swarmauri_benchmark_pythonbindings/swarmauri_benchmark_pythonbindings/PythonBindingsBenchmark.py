from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.benchmarks.BenchmarkBase import BenchmarkBase
from swarmauri_benchmarkrecords_default import BenchmarkPlan, BenchmarkReport
from swarmauri_benchmark_evolution import EvolutionBenchmark


@ComponentBase.register_type(BenchmarkBase, "PythonBindingsBenchmark")
class PythonBindingsBenchmark(BenchmarkBase):
    """Evaluate Python binding discovery against fixed public API
    fixtures."""

    type: Literal["PythonBindingsBenchmark"] = "PythonBindingsBenchmark"

    def run(self, plan: BenchmarkPlan) -> BenchmarkReport:
        return EvolutionBenchmark().run(plan)

    @staticmethod
    def checks(discover):
        from .fixtures import checks

        return checks(discover)
