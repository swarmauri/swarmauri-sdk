from typing import Literal
from collections.abc import Callable, Mapping
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.experiments.types import IExperimentPlan
from swarmauri_core.experiments.types import (
    Checks,
)


@ComponentBase.register_model()
class ExperimentPlanBase(IExperimentPlan, ComponentBase):
    """Validated immutable ExperimentPlan value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ExperimentPlanBase"] = "ExperimentPlanBase"
    resource: Literal["ExperimentPlan"] = ResourceTypes.EXPERIMENT_PLAN.value
    candidates: tuple[str, ...]
    evaluate: Callable[[str], Checks]
    reconcile: Callable[[Mapping[str, Checks]], str] | None = None
    conditions: Callable[[str], Mapping[str, str]] | None = None
    holdout: Callable[[str], Checks] | None = None

    def __init__(self, *args, **data):
        bind_fields(IExperimentPlan, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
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

    def __post_init__(self):
        if (
            not self.candidates
            or not all(self.candidates)
            or len(set(self.candidates)) != len(self.candidates)
        ):
            raise ValueError("Require distinct nonempty candidates")
