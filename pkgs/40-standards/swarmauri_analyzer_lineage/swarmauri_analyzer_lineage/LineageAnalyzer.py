from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.analyzers.AnalyzerBase import AnalyzerBase
from swarmauri_base.fitness.population import Study, Analysis
from swarmauri_measurement_lineage_survival import LineageSurvivalMeasurement


@ComponentBase.register_type(AnalyzerBase, "LineageAnalyzer")
class LineageAnalyzer(AnalyzerBase[Study, Analysis]):
    """Identify surviving parent lines."""

    type: Literal["LineageAnalyzer"] = "LineageAnalyzer"

    def analyze(self, request: Study) -> Analysis:
        return Analysis(
            (("survival", LineageSurvivalMeasurement().calculate(request)),),
            tuple(
                sorted(
                    {
                        p
                        for r in request.rows
                        if r.id in request.survivors
                        for p in r.parents
                    }
                )
            ),
        )
