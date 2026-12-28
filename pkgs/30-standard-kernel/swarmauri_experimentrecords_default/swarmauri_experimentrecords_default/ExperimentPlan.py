from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.experiments.ExperimentPlanBase import ExperimentPlanBase


@ComponentBase.register_type(ExperimentPlanBase, "ExperimentPlan")
class ExperimentPlan(ExperimentPlanBase):
    """Default ExperimentPlan implementation."""

    type: Literal["ExperimentPlan"] = "ExperimentPlan"
