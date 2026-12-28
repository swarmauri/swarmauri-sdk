from swarmauri_core.experiments.types import IExperimentPlan
from swarmauri_core.experiments.types import IExperimentResult
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.experiments.ExperimentBase import ExperimentBase


@ComponentBase.register_type(ExperimentBase, "ParallelExperiment")
class ParallelExperiment(ExperimentBase):
    """Evaluate independent candidates concurrently and preserve
    deterministic order."""

    type: Literal["ParallelExperiment"] = "ParallelExperiment"

    def run(self, plan: IExperimentPlan) -> IExperimentResult:
        from concurrent.futures import ThreadPoolExecutor

        with ThreadPoolExecutor(
            max_workers=min(8, len(plan.candidates))
        ) as pool:
            rows = pool.map(plan.evaluate, plan.candidates)
            return self.select(
                {
                    c: dict(row)
                    for c, row in zip(plan.candidates, rows, strict=True)
                }
            )
