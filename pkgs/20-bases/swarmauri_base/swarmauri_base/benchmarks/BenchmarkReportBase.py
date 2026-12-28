from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.benchmarks.types import IBenchmarkReport
from swarmauri_core.experiments.types import (
    IExperimentResult,
)


@ComponentBase.register_model()
class BenchmarkReportBase(IBenchmarkReport, ComponentBase):
    """Validated immutable BenchmarkReport value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["BenchmarkReportBase"] = "BenchmarkReportBase"
    resource: Literal["BenchmarkReport"] = ResourceTypes.BENCHMARK_REPORT.value
    results: tuple[IExperimentResult, ...]
    passed: int
    total: int

    def __init__(self, *args, **data):
        bind_fields(IBenchmarkReport, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key) for key in domain_fields(IBenchmarkReport)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IBenchmarkReport, self
        ) == identity(IBenchmarkReport, other)

    def __hash__(self):
        return hash(identity(IBenchmarkReport, self))

    @property
    def score(self) -> float:
        return self.passed / self.total
