from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.selectors.SelectorBase import SelectorBase
from swarmauri_base.fitness.selection import Selection, Selected, rank
from swarmauri_measurement_pareto_dominance import ParetoDominanceMeasurement


@ComponentBase.register_type(SelectorBase, "ParetoImprovementSelector")
class ParetoImprovementSelector(SelectorBase[Selection, Selected]):
    """Keep the incumbent unless an eligible alternative dominates it."""

    type: Literal["ParetoImprovementSelector"] = "ParetoImprovementSelector"

    def select(self, request: Selection) -> Selected:
        rows = request.eligible()
        if not rows:
            return Selected((), "no_feasible_candidate")
        base = next((r for r in rows if r.id == request.incumbent), None)
        if base is None:
            raise ValueError("Require feasible incumbent")
        dominates = ParetoDominanceMeasurement().evaluate
        rows = sorted(
            (
                r
                for r in rows
                if dominates(
                    r.fitness.utilities,
                    base.fitness.utilities,
                    ("max",) * len(base.fitness.values),
                )
            ),
            key=rank,
        ) or [base]
        return Selected(
            tuple(r.id for r in rows[: request.count]), "pareto_improvement"
        )
