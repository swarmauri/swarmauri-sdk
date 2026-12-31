from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.analyzers.AnalyzerBase import AnalyzerBase
from swarmauri_base.fitness.population import Study, Analysis
from collections import Counter
from swarmauri_base.fitness.population import outcomes


@ComponentBase.register_type(AnalyzerBase, "MutationEffectivenessAnalyzer")
class MutationEffectivenessAnalyzer(AnalyzerBase[Study, Analysis]):
    """Count outcomes by operator against actual parents."""

    type: Literal["MutationEffectivenessAnalyzer"] = (
        "MutationEffectivenessAnalyzer"
    )

    def analyze(self, request: Study) -> Analysis:
        counts = Counter(
            (r.operator, kind) for r, kind, _ in outcomes(request)
        )
        return Analysis(
            tuple((op + "." + k, v) for (op, k), v in sorted(counts.items()))
        )
