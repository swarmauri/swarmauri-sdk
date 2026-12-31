from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.selectors.SelectorBase import SelectorBase
from swarmauri_base.fitness.selection import Selection, Selected, rank


@ComponentBase.register_type(SelectorBase, "ConstraintBudgetSelector")
class ConstraintBudgetSelector(SelectorBase[Selection, Selected]):
    """Minimize feasible cost and break ties by objective priority."""

    type: Literal["ConstraintBudgetSelector"] = "ConstraintBudgetSelector"

    def select(self, request: Selection) -> Selected:
        rows = request.eligible()
        if not rows:
            return Selected((), "no_feasible_candidate")
        rows.sort(key=lambda r: (r.cost, rank(r)))
        return Selected(
            tuple(r.id for r in rows[: request.count]), "constraint_budget"
        )
