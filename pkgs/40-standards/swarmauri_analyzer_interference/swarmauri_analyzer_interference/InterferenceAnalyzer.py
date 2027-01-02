from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.analyzers.AnalyzerBase import AnalyzerBase
from swarmauri_base.fitness.population import Study, Analysis
from swarmauri_measurement_constraint_interference import (
    ConstraintInterferenceMeasurement,
)


@ComponentBase.register_type(AnalyzerBase, "InterferenceAnalyzer")
class InterferenceAnalyzer(AnalyzerBase[Study, Analysis]):
    """Count losses on matched observations."""

    type: Literal["InterferenceAnalyzer"] = "InterferenceAnalyzer"

    def analyze(self, request: Study) -> Analysis:
        a = {i: {"check": x} for i, (x, y) in enumerate(request.transitions)}
        b = {i: {"check": y} for i, (x, y) in enumerate(request.transitions)}
        return Analysis(
            (
                (
                    "loss",
                    ConstraintInterferenceMeasurement().evaluate(
                        a, b, protect="check"
                    ),
                ),
            )
        )
