from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.analyzers.AnalyzerBase import AnalyzerBase
from swarmauri_base.fitness.population import Study, Analysis
from collections import Counter


@ComponentBase.register_type(AnalyzerBase, "FailureAnalyzer")
class FailureAnalyzer(AnalyzerBase[Study, Analysis]):
    """Count each failure at most once per candidate."""

    type: Literal["FailureAnalyzer"] = "FailureAnalyzer"

    def analyze(self, request: Study) -> Analysis:
        return Analysis(
            tuple(
                sorted(
                    Counter(
                        k for r in request.rows for k in set(r.failures)
                    ).items()
                )
            )
            or (("failed", 0),)
        )
