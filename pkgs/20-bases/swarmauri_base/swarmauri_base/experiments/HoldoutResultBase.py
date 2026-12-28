from typing import Literal
from collections.abc import Mapping
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.experiments.types import IHoldoutResult
from swarmauri_core.experiments.types import (
    Checks,
)


@ComponentBase.register_model()
class HoldoutResultBase(IHoldoutResult, ComponentBase):
    """Validated immutable HoldoutResult value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["HoldoutResultBase"] = "HoldoutResultBase"
    resource: Literal["HoldoutResult"] = ResourceTypes.HOLDOUT_RESULT.value
    observations: Mapping[str, Checks]
    selected: str
    validation: Checks

    def __init__(self, *args, **data):
        bind_fields(IHoldoutResult, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key) for key in domain_fields(IHoldoutResult)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IHoldoutResult, self
        ) == identity(IHoldoutResult, other)

    def __hash__(self):
        return hash(identity(IHoldoutResult, self))

    def __post_init__(self):
        if self.selected not in self.observations:
            raise ValueError("Unknown selection")
        required = self.observations[self.selected].keys()
        if not required or any(
            (
                row.keys() != required
                or any((type(x) is not bool for x in row.values()))
                for row in self.observations.values()
            )
        ):
            raise ValueError("Expected aligned explicit binary outcomes")
        if not self.validation or any(
            (type(v) is not bool for v in self.validation.values())
        ):
            raise ValueError("Require explicit holdout outcomes")
        if self.validation.keys() & self.observations[self.selected].keys():
            raise ValueError("Development and validation checks overlap")
