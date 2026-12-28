from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.benchmarks.BenchmarkPlanBase import BenchmarkPlanBase


@ComponentBase.register_type(BenchmarkPlanBase, "BenchmarkPlan")
class BenchmarkPlan(BenchmarkPlanBase):
    """Default BenchmarkPlan implementation."""

    type: Literal["BenchmarkPlan"] = "BenchmarkPlan"
