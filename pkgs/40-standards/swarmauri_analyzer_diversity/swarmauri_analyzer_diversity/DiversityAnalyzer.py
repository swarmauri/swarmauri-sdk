from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.analyzers.AnalyzerBase import AnalyzerBase
from swarmauri_base.fitness.population import Study, Analysis
from swarmauri_measurement_population_diversity import (
    PopulationDiversityMeasurement,
)


@ComponentBase.register_type(AnalyzerBase, "DiversityAnalyzer")
class DiversityAnalyzer(AnalyzerBase[Study, Analysis]):
    """Summarize distinct fitness vectors."""

    type: Literal["DiversityAnalyzer"] = "DiversityAnalyzer"

    def analyze(self, request: Study) -> Analysis:
        return Analysis(
            (
                (
                    "distinct",
                    PopulationDiversityMeasurement().calculate(request),
                ),
            )
        )
