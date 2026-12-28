from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.benchmarks.BenchmarkBase import BenchmarkBase
from swarmauri_benchmarkrecords_default import BenchmarkPlan, BenchmarkReport
from swarmauri_benchmark_evolution import EvolutionBenchmark


@ComponentBase.register_type(BenchmarkBase, "RepositoryDevelopmentBenchmark")
class RepositoryDevelopmentBenchmark(BenchmarkBase):
    """Score repository changes against paired task expectations
    and timing observations."""

    type: Literal["RepositoryDevelopmentBenchmark"] = (
        "RepositoryDevelopmentBenchmark"
    )

    def run(self, plan: BenchmarkPlan) -> BenchmarkReport:
        return EvolutionBenchmark().run(plan)

    @staticmethod
    def report(records):
        from .score import detection, paired

        return {
            "findings": detection(records["cases"]),
            "timing": paired(records["sessions"]),
        }
