from dataclasses import dataclass
from swarmauri_core.analyzers.IAnalyzer import IAnalyzer
from swarmauri_values.evolution.population import (
    Scored as Scored,
    Study as Study,
    Analysis as Analysis,
    validate as validate,
)


@dataclass(frozen=True)
class AnalysisRequest:
    study: Study
    checks: tuple[tuple[str, IAnalyzer[Study, Analysis]], ...]


def outcomes(study: Study):
    """Compare each child to each parent separately in utility space."""
    index = {r.id: r for r in study.rows}
    for child in study.rows:
        for key in child.parents:
            if key not in index:
                raise ValueError("Missing parent")
            a, b = index[key].fitness, child.fitness
            changes = tuple(y - x for x, y in zip(a.utilities, b.utilities))
            if a.feasible != b.feasible:
                kind = "beneficial" if b.feasible else "deleterious"
            elif not b.feasible:
                kind = "infeasible"
            elif not any(changes):
                kind = "neutral"
            elif min(changes) >= 0:
                kind = "beneficial"
            elif max(changes) <= 0:
                kind = "deleterious"
            else:
                kind = "mixed"
            yield child, kind, changes
