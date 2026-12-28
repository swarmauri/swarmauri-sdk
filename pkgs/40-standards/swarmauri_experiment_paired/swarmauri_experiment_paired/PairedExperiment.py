from swarmauri_core.experiments.types import IExperimentPlan
from swarmauri_core.experiments.types import IExperimentResult
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.experiments.ExperimentBase import ExperimentBase


@ComponentBase.register_type(ExperimentBase, "PairedExperiment")
class PairedExperiment(ExperimentBase):
    """Compare exactly two candidates on aligned checks."""

    type: Literal["PairedExperiment"] = "PairedExperiment"

    def run(self, plan: IExperimentPlan) -> IExperimentResult:
        if len(plan.candidates) != 2:
            raise ValueError("Exactly two candidates required")
        return self.select(
            {c: dict(plan.evaluate(c)) for c in plan.candidates}
        )
