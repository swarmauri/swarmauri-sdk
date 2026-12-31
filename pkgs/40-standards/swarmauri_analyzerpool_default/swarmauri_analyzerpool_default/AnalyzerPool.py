from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.analyzer_pools.AnalyzerPoolBase import AnalyzerPoolBase
from swarmauri_base.fitness.population import AnalysisRequest, Analysis


@ComponentBase.register_type(AnalyzerPoolBase, "AnalyzerPool")
class AnalyzerPool(AnalyzerPoolBase[AnalysisRequest, dict[str, Analysis]]):
    """Collect independent named analyses of a single study."""

    type: Literal["AnalyzerPool"] = "AnalyzerPool"

    def analyze(self, request: AnalysisRequest) -> dict[str, Analysis]:
        if not request.checks or len(dict(request.checks)) != len(
            request.checks
        ):
            raise ValueError("Require distinct analyses")
        return {k: v.analyze(request.study) for k, v in request.checks}
