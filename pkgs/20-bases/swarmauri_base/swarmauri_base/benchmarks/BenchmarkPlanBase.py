from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.benchmarks.types import IBenchmarkPlan
from swarmauri_core.experiments.types import (
    IExperimentPlan,
)
from swarmauri_core.experiments import IExperiment


@ComponentBase.register_model()
class BenchmarkPlanBase(IBenchmarkPlan, ComponentBase):
    """Validated immutable BenchmarkPlan value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["BenchmarkPlanBase"] = "BenchmarkPlanBase"
    resource: Literal["BenchmarkPlan"] = ResourceTypes.BENCHMARK_PLAN.value
    experiment: IExperiment
    tasks: tuple[IExperimentPlan, ...]

    def __init__(self, *args, **data):
        bind_fields(IBenchmarkPlan, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key) for key in domain_fields(IBenchmarkPlan)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IBenchmarkPlan, self
        ) == identity(IBenchmarkPlan, other)

    def __hash__(self):
        return hash(identity(IBenchmarkPlan, self))

    def __post_init__(self):
        if not self.tasks:
            raise ValueError("Empty benchmark")
