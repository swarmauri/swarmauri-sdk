from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.analyzers.AnalyzerBase import AnalyzerBase
from swarmauri_base.fitness.population import Study, Analysis
from swarmauri_evaluator_pareto import ParetoEvaluator
from swarmauri_measurement_pareto_hypervolume import (
    ParetoHypervolumeMeasurement,
)


@ComponentBase.register_type(AnalyzerBase, "ParetoAnalyzer")
class ParetoAnalyzer(AnalyzerBase[Study, Analysis]):
    """Identify feasible frontier members and optionally measure volume
    in utility space."""

    type: Literal["ParetoAnalyzer"] = "ParetoAnalyzer"

    def analyze(self, request: Study) -> Analysis:
        vectors = {r.id: r.fitness.utilities for r in request.rows}
        members = (
            ParetoEvaluator()
            .evaluate(
                vectors,
                directions=("max",) * len(request.rows[0].fitness.values),
                eligible={r.id: r.fitness.feasible for r in request.rows},
            )
            .members
        )
        volume = (
            ParetoHypervolumeMeasurement().evaluate(
                [vectors[k] for k in members], reference=request.reference
            )
            if request.reference and members
            else None
        )
        return Analysis(
            (("size", len(members)), ("volume", volume)), tuple(members)
        )
