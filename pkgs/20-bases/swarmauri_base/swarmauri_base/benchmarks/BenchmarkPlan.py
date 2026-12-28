from swarmauri_values.benchmarks import BenchmarkPlan as PlanData
from pydantic import BaseModel, ConfigDict
from swarmauri_core.benchmarks.types import IBenchmarkPlan
from swarmauri_core.experiments import IExperiment
from swarmauri_core.experiments.types import (
    IExperimentPlan,
)

from swarmauri_base._record_fields import bind_fields, domain_fields, identity


class BenchmarkPlan(IBenchmarkPlan, BaseModel):
    """Validated immutable BenchmarkPlan value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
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

    def portable(self) -> PlanData:
        """Project only data suitable for a separate runner."""
        return PlanData(
            tasks=tuple({"candidates": task.candidates} for task in self.tasks)
        )

    def __post_init__(self):
        self.portable()
