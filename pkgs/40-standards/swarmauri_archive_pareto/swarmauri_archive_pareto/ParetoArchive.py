from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.archives.ArchiveBase import ArchiveBase
from swarmauri_base.fitness.selection import Selection, ArchiveUpdate, Snapshot
from swarmauri_selector_pareto import ParetoSelector


@ComponentBase.register_type(ArchiveBase, "ParetoArchive")
class ParetoArchive(ArchiveBase[ArchiveUpdate, Snapshot]):
    """Maintain an immutable pareto archive with membership history."""

    type: Literal["ParetoArchive"] = "ParetoArchive"

    def update(self, request: ArchiveUpdate) -> Snapshot:
        rows = request.merged()
        choice = ParetoSelector().select(
            Selection(rows, request.capacity or len(rows))
        )
        index = {r.id: r for r in rows}
        return Snapshot(
            tuple(index[k] for k in choice.ids),
            request.prior.history + (choice.ids,),
        )
