from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.experiments.ExperimentBase import ExperimentBase
from swarmauri_experimentrecords_default import (
    ExperimentPlan,
    ExperimentResult,
)


@ComponentBase.register_type(ExperimentBase, "PairedExperiment")
class PairedExperiment(ExperimentBase):
    """Compare exactly two candidates on aligned checks."""

    type: Literal["PairedExperiment"] = "PairedExperiment"

    def run(self, plan: ExperimentPlan) -> ExperimentResult:
        if len(plan.candidates) != 2:
            raise ValueError("Exactly two candidates required")
        return self.select(
            {c: dict(plan.evaluate(c)) for c in plan.candidates}
        )
