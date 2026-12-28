from pydantic import BaseModel, ConfigDict
from swarmauri_core.measurements.types import IObservation

from swarmauri_values._record_fields import (
    bind_fields,
    domain_fields,
    identity,
)


class Observation(IObservation, BaseModel):
    """Validated immutable Observation value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    expected: bool
    observed: bool | None

    def __init__(self, *args, **data):
        bind_fields(IObservation, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
        return {key: getattr(self, key) for key in domain_fields(IObservation)}

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IObservation, self
        ) == identity(IObservation, other)

    def __hash__(self):
        return hash(identity(IObservation, self))

    def __post_init__(self):
        if type(self.expected) is not bool or (
            self.observed is not None and type(self.observed) is not bool
        ):
            raise ValueError("Expected explicit boolean evidence or unknown")
