from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.analyzers.AnalyzerBase import AnalyzerBase
from swarmauri_base.fitness.population import Study, Analysis
from swarmauri_measurement_constraint_interaction import (
    ConstraintInteractionMeasurement,
)


@ComponentBase.register_type(AnalyzerBase, "InteractionAnalyzer")
class InteractionAnalyzer(AnalyzerBase[Study, Analysis]):
    """Report a factorial contrast from a complete design."""

    type: Literal["InteractionAnalyzer"] = "InteractionAnalyzer"

    def analyze(self, request: Study) -> Analysis:
        if len(dict(request.cells)) != len(request.cells):
            raise ValueError("Duplicate cell")
        return Analysis(
            (
                (
                    "contrast",
                    ConstraintInteractionMeasurement().evaluate(
                        dict(request.cells), factors=request.factors
                    ),
                ),
            )
        )
