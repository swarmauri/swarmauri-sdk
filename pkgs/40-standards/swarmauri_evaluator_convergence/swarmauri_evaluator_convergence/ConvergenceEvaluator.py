from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from swarmauri_base.knowledge_archives.observations import (
    gaps,
)


@ComponentBase.register_type(StructuredEvaluatorBase, "ConvergenceEvaluator")
class ConvergenceEvaluator(StructuredEvaluatorBase):
    """Choose inspection, reconciliation, discovery or completion
    from aligned evidence."""

    type: Literal["ConvergenceEvaluator"] = "ConvergenceEvaluator"

    def evaluate(self, history, **kwargs):
        g = gaps(history)
        route = (
            "inspect"
            if g["unknown"]
            else "reconcile"
            if g["reconciliation"]
            else "discover"
            if g["knowledge"]
            else "complete"
        )
        return dict(route=route, **g)
