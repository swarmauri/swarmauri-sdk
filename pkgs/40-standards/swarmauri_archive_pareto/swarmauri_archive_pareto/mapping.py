"""Convert keyed scores at the boundary of the typed population API."""

from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored
from dataclasses import dataclass
from .ParetoArchive import ParetoArchive as Archive


@dataclass(frozen=True)
class RevisionHistory:
    members: dict
    history: dict


def archive_revisions(subject, *, directions, eligible=None):
    """Archive nondominated observations in arrival order."""
    if not isinstance(subject, dict) or not subject:
        raise ValueError("Empty history")
    directions = tuple(directions)
    if not directions or any(x not in ("min", "max") for x in directions):
        raise ValueError("Specify all objective directions")
    flags = dict.fromkeys(subject, True) if eligible is None else eligible
    if (
        not isinstance(flags, dict)
        or set(flags) != set(subject)
        or any(type(x) is not bool for x in flags.values())
    ):
        raise ValueError("Expected eligibility per revision")
    from swarmauri_base.fitness.selection import ArchiveUpdate, Snapshot

    archive = Archive()
    snapshot = Snapshot()
    history = {}
    keys = list(subject)
    objectives = tuple(
        Objective(str(i), "score", d) for i, d in enumerate(directions)
    )
    values = {k: tuple(v) for k, v in subject.items()}
    for i, k in enumerate(keys):
        scored = Scored(str(i), Fitness(objectives, values[k], flags[k]))
        snapshot = archive.update(ArchiveUpdate(snapshot, (scored,)))
        history[k] = tuple(
            keys[int(j)] for j in sorted(snapshot.history[-1], key=int)
        )
    return RevisionHistory({k: values[k] for k in history[keys[-1]]}, history)
