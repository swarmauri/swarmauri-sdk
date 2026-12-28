from swarmauri_values.experiments import ExperimentPlan as PlanData
from collections.abc import Callable, Mapping
from pydantic import ConfigDict
from pydantic import BaseModel, PrivateAttr, model_serializer
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.experiments.types import IExperimentPlan
from swarmauri_core.experiments.types import (
    Checks,
)


class ExperimentBinding(IExperimentPlan, BaseModel):
    """Bind a portable ExperimentPlan to local execution handles."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    candidates: tuple[str, ...]
    evaluate: Callable[[str], Checks]
    reconcile: Callable[[Mapping[str, Checks]], str] | None = None
    conditions: Callable[[str], Mapping[str, str]] | None = None
    holdout: Callable[[str], Checks] | None = None

    _plan: PlanData = PrivateAttr()

    def __init__(self, *args, **data):
        bind_fields(IExperimentPlan, args, data)
        super().__init__(**data)
        self._plan = PlanData(candidates=self.candidates)

    def to_payload(self) -> dict[str, object]:
        """Local arguments for revised(), including callbacks."""
        return {
            key: getattr(self, key) for key in domain_fields(IExperimentPlan)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IExperimentPlan, self
        ) == identity(IExperimentPlan, other)

    def __hash__(self):
        return hash(identity(IExperimentPlan, self))

    def portable(self) -> PlanData:
        """Project only data suitable for a separate runner."""
        return self._plan

    @model_serializer
    def _serialize_plan(self) -> PlanData:
        return self.portable()


# Compatibility for existing imports and positional callers.
ExperimentPlan = ExperimentBinding
