from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.experiments.ExperimentBase import ExperimentBase
from swarmauri_experimentrecords_default import (
    ExperimentPlan,
    ExperimentResult,
)


@ComponentBase.register_type(ExperimentBase, "ConvergenceExperiment")
class ConvergenceExperiment(ExperimentBase):
    """Verify a reconciled candidate and retain previously
    demonstrated gains."""

    type: Literal["ConvergenceExperiment"] = "ConvergenceExperiment"

    def run(self, plan: ExperimentPlan) -> ExperimentResult:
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
