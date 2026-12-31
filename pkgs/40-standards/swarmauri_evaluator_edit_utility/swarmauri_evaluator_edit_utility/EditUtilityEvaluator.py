from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from math import isfinite
from swarmauri_evaluator_task_fulfillment import TaskFulfillmentEvaluator


@ComponentBase.register_type(StructuredEvaluatorBase, "EditUtilityEvaluator")
class EditUtilityEvaluator(StructuredEvaluatorBase):
    """Gate brevity gains on meaning, instructions and density."""

    type: Literal["EditUtilityEvaluator"] = "EditUtilityEvaluator"

    def evaluate(
        self,
        subject,
        *,
        equivalent: bool,
        adherent: bool,
        density,
        needs_edit=True,
    ) -> bool:
        before, after = subject
        a, b = density
        if (
            type(needs_edit) is not bool
            or any(type(x) is not int or x <= 0 for x in (before, after))
            or any(
                type(x) not in (int, float) or not isfinite(x) or x < 0
                for x in (a, b)
            )
        ):
            raise ValueError(
                "Expected positive lengths and finite nonnegative densities"
            )
        return TaskFulfillmentEvaluator().evaluate(
            dict(
                meaning=equivalent,
                instructions=adherent,
                density=b >= a,
                edit=after < before if needs_edit else after <= before,
            ),
            required=("meaning", "instructions", "density", "edit"),
        )
