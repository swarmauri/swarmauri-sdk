from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.archives.ArchiveBase import ArchiveBase
from swarmauri_base.fitness.selection import Selection, ArchiveUpdate, Snapshot
from swarmauri_selector_elitist import ElitistSelector


@ComponentBase.register_type(ArchiveBase, "EliteArchive")
class EliteArchive(ArchiveBase[ArchiveUpdate, Snapshot]):
    """Maintain an immutable elite archive with membership history."""

    type: Literal["EliteArchive"] = "EliteArchive"

    def update(self, request: ArchiveUpdate) -> Snapshot:
        rows = request.merged()
        choice = ElitistSelector().select(
            Selection(rows, request.capacity or len(rows))
        )
        index = {r.id: r for r in rows}
        return Snapshot(
            tuple(index[k] for k in choice.ids),
            request.prior.history + (choice.ids,),
        )
