from swarmauri_core.benchmarks.types import IBenchmarkPlan
from swarmauri_core.benchmarks.types import IBenchmarkReport
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.benchmarks.BenchmarkBase import BenchmarkBase
from swarmauri_benchmarkrecords_default import BenchmarkReport


@ComponentBase.register_type(BenchmarkBase, "EvolutionBenchmark")
class EvolutionBenchmark(BenchmarkBase):
    """Measure verified check coverage after non-regressing
    selection across tasks."""

    type: Literal["EvolutionBenchmark"] = "EvolutionBenchmark"

    def run(self, plan: IBenchmarkPlan) -> IBenchmarkReport:
        results = tuple(plan.experiment.run(task) for task in plan.tasks)
        passed = total = 0
        for task, result in zip(plan.tasks, results, strict=True):
            rows = result.observations
            current = rows[result.selected]
            if any(
                value and not current[k]
                for k, value in rows[task.candidates[0]].items()
            ):
                raise ValueError("Regression against incumbent")
            passed += sum(current.values())
            total += len(current)
        return BenchmarkReport(results, passed, total)
