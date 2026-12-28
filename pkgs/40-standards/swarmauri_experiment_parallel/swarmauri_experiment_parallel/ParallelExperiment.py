from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.experiments.ExperimentBase import ExperimentBase
from swarmauri_experimentrecords_default import (
    ExperimentPlan,
    ExperimentResult,
)


@ComponentBase.register_type(ExperimentBase, "ParallelExperiment")
class ParallelExperiment(ExperimentBase):
    """Evaluate independent candidates concurrently and preserve
    deterministic order."""

    type: Literal["ParallelExperiment"] = "ParallelExperiment"

    def run(self, plan: ExperimentPlan) -> ExperimentResult:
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
