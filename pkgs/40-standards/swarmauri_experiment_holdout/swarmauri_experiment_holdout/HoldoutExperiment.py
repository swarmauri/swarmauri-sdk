from swarmauri_core.experiments.types import IExperimentPlan
from swarmauri_core.experiments.types import IHoldoutResult
from swarmauri_core.experiments.IHoldoutExperiment import IHoldoutExperiment
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.experiments.ExperimentBase import ExperimentBase
from swarmauri_experimentrecords_default import HoldoutResult


@ComponentBase.register_type(ExperimentBase, "HoldoutExperiment")
class HoldoutExperiment(ExperimentBase, IHoldoutExperiment):
    """Score a frozen development winner once on separate
    validation checks."""

    type: Literal["HoldoutExperiment"] = "HoldoutExperiment"

    def run(self, plan: IExperimentPlan) -> IHoldoutResult:
        if plan.holdout is None:
            raise ValueError("Missing holdout")
        result = self.select(
            {k: dict(plan.evaluate(k)) for k in plan.candidates}
        )
        validation = dict(plan.holdout(result.selected))
        return HoldoutResult(result.observations, result.selected, validation)
