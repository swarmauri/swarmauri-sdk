from swarmauri_values.benchmarks import BenchmarkPlan as PlanData
from pydantic import BaseModel, PrivateAttr, model_serializer, ConfigDict
from swarmauri_core.benchmarks.types import IBenchmarkPlan
from swarmauri_core.experiments import IExperiment
from swarmauri_core.experiments.types import (
    IExperimentPlan,
)

from swarmauri_base._record_fields import bind_fields, domain_fields, identity


class BenchmarkBinding(IBenchmarkPlan, BaseModel):
    """Bind a portable BenchmarkPlan to local execution handles."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    experiment: IExperiment
    tasks: tuple[IExperimentPlan, ...]

    _plan: PlanData = PrivateAttr()

    def __init__(self, *args, **data):
        bind_fields(IBenchmarkPlan, args, data)
        super().__init__(**data)
        self._plan = PlanData(
            tasks=tuple({"candidates": task.candidates} for task in self.tasks)
        )

    def to_payload(self) -> dict[str, object]:
        """Local arguments for revised(), including callbacks."""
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
        return self._plan

    @model_serializer
    def _serialize_plan(self) -> PlanData:
        return self.portable()


# Compatibility for existing imports and positional callers.
BenchmarkPlan = BenchmarkBinding
