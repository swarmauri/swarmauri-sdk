from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.analyzers.AnalyzerBase import AnalyzerBase
from swarmauri_base.fitness.population import Study, Analysis
from swarmauri_measurement_theil_sen_slope import TheilSenSlopeMeasurement


@ComponentBase.register_type(AnalyzerBase, "ConvergenceAnalyzer")
class ConvergenceAnalyzer(AnalyzerBase[Study, Analysis]):
    """Estimate signed Theil-Sen progress from ordered utility
    observations."""

    type: Literal["ConvergenceAnalyzer"] = "ConvergenceAnalyzer"

    def analyze(self, request: Study) -> Analysis:
        if len(request.history) < 2:
            return Analysis((("slope", None),))
        return Analysis(
            (
                (
                    "slope",
                    TheilSenSlopeMeasurement().evaluate(
                        range(len(request.history)), request.history
                    ),
                ),
            )
        )
