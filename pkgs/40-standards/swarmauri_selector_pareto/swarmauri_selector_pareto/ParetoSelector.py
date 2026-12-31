from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.selectors.SelectorBase import SelectorBase
from swarmauri_base.fitness.selection import Selection, Selected, rank
from swarmauri_evaluator_pareto import ParetoEvaluator


@ComponentBase.register_type(SelectorBase, "ParetoSelector")
class ParetoSelector(SelectorBase[Selection, Selected]):
    """Keep nondominated feasible candidates up to the requested limit."""

    type: Literal["ParetoSelector"] = "ParetoSelector"

    def select(self, request: Selection) -> Selected:
        rows = request.eligible()
        if not rows:
            return Selected((), "no_feasible_candidate")
        front = ParetoEvaluator().evaluate(
            {r.id: r.fitness.utilities for r in rows},
            directions=("max",) * len(rows[0].fitness.values),
        )
        rows = sorted((r for r in rows if r.id in front.members), key=rank)
        return Selected(tuple(r.id for r in rows[: request.count]), "pareto")
