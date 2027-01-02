from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.analyzers.AnalyzerBase import AnalyzerBase
from swarmauri_base.fitness.population import Study, Analysis
from statistics import mean


@ComponentBase.register_type(AnalyzerBase, "PopulationAnalyzer")
class PopulationAnalyzer(AnalyzerBase[Study, Analysis]):
    """Summarize each objective in its original units."""

    type: Literal["PopulationAnalyzer"] = "PopulationAnalyzer"

    def analyze(self, request: Study) -> Analysis:
        values = []
        for i, o in enumerate(request.rows[0].fitness.objectives):
            xs = [r.fitness.values[i] for r in request.rows]
            values.extend(
                [
                    (o.name + ".mean", mean(xs)),
                    (o.name + ".min", min(xs)),
                    (o.name + ".max", max(xs)),
                ]
            )
        return Analysis(tuple(values))
