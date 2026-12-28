from swarmauri_core.experiments.types import IExperimentPlan
from swarmauri_core.experiments.types import IExperimentResult
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.experiments.ExperimentBase import ExperimentBase
from pydantic import StrictBool


@ComponentBase.register_type(ExperimentBase, "ReplayExperiment")
class ReplayExperiment(ExperimentBase):
    """Select from archived outcomes without calling the evaluator."""

    type: Literal["ReplayExperiment"] = "ReplayExperiment"
    records: dict[str, dict[str, StrictBool]]

    def run(self, plan: IExperimentPlan) -> IExperimentResult:
        return self.select({c: dict(self.records[c]) for c in plan.candidates})
