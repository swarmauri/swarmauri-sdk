from swarmauri_core.experiments.types import IExperimentPlan
from swarmauri_core.experiments.types import IExperimentResult
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.experiments.ExperimentBase import ExperimentBase


@ComponentBase.register_type(ExperimentBase, "ConvergenceExperiment")
class ConvergenceExperiment(ExperimentBase):
    """Verify a reconciled candidate and retain previously
    demonstrated gains."""

    type: Literal["ConvergenceExperiment"] = "ConvergenceExperiment"

    def run(self, plan: IExperimentPlan) -> IExperimentResult:
        from copy import deepcopy

        if plan.reconcile is None:
            raise ValueError("Missing reconciliation function")
        rows = {c: dict(plan.evaluate(c)) for c in plan.candidates}
        best = self.select(rows).selected
        candidate = plan.reconcile(deepcopy(rows))
        if not candidate or candidate in rows:
            raise ValueError("Require a fresh candidate")
        rows[candidate] = dict(plan.evaluate(candidate))
        return self.select({best: rows[best], **rows})
