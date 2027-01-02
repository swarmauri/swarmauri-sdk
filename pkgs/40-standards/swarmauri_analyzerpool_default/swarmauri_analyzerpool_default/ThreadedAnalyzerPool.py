from concurrent.futures import ThreadPoolExecutor
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.analyzer_pools.AnalyzerPoolBase import AnalyzerPoolBase
from swarmauri_base.fitness.population import AnalysisRequest, Analysis


@ComponentBase.register_type(AnalyzerPoolBase, "ThreadedAnalyzerPool")
class ThreadedAnalyzerPool(
    AnalyzerPoolBase[AnalysisRequest, dict[str, Analysis]]
):
    """Collect thread-safe analyzers concurrently in caller order."""

    type: Literal["ThreadedAnalyzerPool"] = "ThreadedAnalyzerPool"

    def analyze(self, request: AnalysisRequest) -> dict[str, Analysis]:
        if not request.checks or len(dict(request.checks)) != len(
            request.checks
        ):
            raise ValueError("Require distinct analyses")
        with ThreadPoolExecutor(
            max_workers=min(8, len(request.checks))
        ) as pool:
            jobs = [
                (k, pool.submit(check.analyze, request.study))
                for k, check in request.checks
            ]
            return {k: job.result() for k, job in jobs}
