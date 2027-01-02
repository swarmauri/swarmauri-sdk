from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.selectors.SelectorBase import SelectorBase
from swarmauri_base.fitness.selection import Selection, Selected, rank
from random import Random


@ComponentBase.register_type(SelectorBase, "TournamentSelector")
class TournamentSelector(SelectorBase[Selection, Selected]):
    """Sample seeded tournaments without repeating survivors."""

    type: Literal["TournamentSelector"] = "TournamentSelector"

    def select(self, request: Selection) -> Selected:
        rows = request.eligible()
        if not rows:
            return Selected((), "no_feasible_candidate")
        rng = Random(request.seed)
        selected = []
        while rows and len(selected) < request.count:
            winner = min(
                rng.sample(rows, min(len(rows), request.tournament)), key=rank
            )
            rows.remove(winner)
            selected.append(winner)
        rows = selected
        return Selected(
            tuple(r.id for r in rows[: request.count]), "tournament"
        )
