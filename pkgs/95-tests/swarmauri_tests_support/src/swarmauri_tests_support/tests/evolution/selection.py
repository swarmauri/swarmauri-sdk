import pytest
from swarmauri_base.fitness.records import Fitness, Objective
from swarmauri_base.fitness.population import Scored
from swarmauri_base.fitness.selection import Selection, ArchiveUpdate, Snapshot
from swarmauri_selector_pareto_improvement import ParetoImprovementSelector
from swarmauri_selector_constraint_budget import ConstraintBudgetSelector
from swarmauri_selector_tournament import TournamentSelector
from swarmauri_selector_pareto import ParetoSelector
from swarmauri_archive_pareto import ParetoArchive


def row(k, q, cost):
    return Scored(
        k,
        Fitness(
            (Objective("q", "pt", limit=1), Objective("cost", "USD", "min")),
            (q, cost),
        ),
        cost,
    )


def test_swap():
    rows = (
        row("a", 2, 2),
        row("b", 3, 3),
        row("c", 3, 2),
        row("d", 1, 1),
        row("e", 0, 0),
    )
    request = Selection(rows, incumbent="a", budget=2)
    ids = [
        s.select(request).ids
        for s in (ParetoImprovementSelector(), ConstraintBudgetSelector())
    ]
    assert ids == [("c",), ("d",)] and request.rows == rows
    assert TournamentSelector().select(request) == TournamentSelector().select(
        request
    )
    assert (
        not ConstraintBudgetSelector()
        .select(Selection(rows, budget=0))
        .feasible
    )
    with pytest.raises(ValueError):
        Selection(rows + rows)
    snap = Snapshot()
    for item in rows:
        snap = ParetoArchive().update(ArchiveUpdate(snap, (item,)))
    assert (
        snap.history[-1]
        == ParetoSelector().select(Selection(rows, 5)).ids
        == ("c", "d")
    )
    assert len(snap.history) == len(rows)
    with pytest.raises(ValueError):
        ParetoArchive().update(ArchiveUpdate(snap, (row("c", 5, 1),)))
