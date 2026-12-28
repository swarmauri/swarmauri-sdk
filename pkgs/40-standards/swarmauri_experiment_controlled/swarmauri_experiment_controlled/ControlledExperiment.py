from swarmauri_core.experiments.types import IExperimentPlan
from swarmauri_core.experiments.types import IExperimentResult
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.experiments.ExperimentBase import ExperimentBase
from swarmauri_core.experiments.IControlledExperiment import (
    IControlledExperiment,
)


@ComponentBase.register_type(ExperimentBase, "ControlledExperiment")
class ControlledExperiment(ExperimentBase, IControlledExperiment):
    """Compare candidates only under identical measured
    experimental conditions."""

    type: Literal["ControlledExperiment"] = "ControlledExperiment"

    def run(self, plan: IExperimentPlan) -> IExperimentResult:
        if plan.conditions is None or len(plan.candidates) < 2:
            raise ValueError("Require control, treatment and conditions")

        def observe(key):
            row = dict(plan.conditions(key))
            if not row or any(
                not isinstance(v, str) or not v.strip()
                for v in (*row.keys(), *row.values())
            ):
                raise ValueError("Missing condition")
            return row

        control = observe(plan.candidates[0])
        rows = {}
        for key in plan.candidates:
            if observe(key) != control:
                raise ValueError("Unmatched conditions")
            rows[key] = dict(plan.evaluate(key))
            if observe(key) != control:
                raise ValueError("Conditions changed during evaluation")
        return self.select(rows)
