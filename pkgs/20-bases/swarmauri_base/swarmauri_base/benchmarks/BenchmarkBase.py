from typing import Literal
from pydantic import Field
from swarmauri_core.benchmarks import IBenchmark
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class BenchmarkBase(IBenchmark, ComponentBase):
    resource: str = Field(default=ResourceTypes.BENCHMARK.value, frozen=True)
    type: Literal["BenchmarkBase"] = "BenchmarkBase"
