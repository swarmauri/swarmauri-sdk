from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.selectors.SelectorBase import SelectorBase
from swarmauri_base.fitness.selection import Selection, Selected, rank


@ComponentBase.register_type(SelectorBase, "ElitistSelector")
class ElitistSelector(SelectorBase[Selection, Selected]):
    """Keep feasible candidates in declared objective priority order."""

    type: Literal["ElitistSelector"] = "ElitistSelector"

    def select(self, request: Selection) -> Selected:
        rows = request.eligible()
        if not rows:
            return Selected((), "no_feasible_candidate")
        rows.sort(key=rank)
        return Selected(tuple(r.id for r in rows[: request.count]), "elitist")
