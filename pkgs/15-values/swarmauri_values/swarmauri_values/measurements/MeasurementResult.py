from typing import Generic, Literal, TypeVar

from pydantic import BaseModel, ConfigDict
from swarmauri_core.measurements.types import IMeasurementResult

from swarmauri_values._record_fields import (
    bind_fields,
    domain_fields,
    identity,
)


R = TypeVar("R")


class MeasurementResult(BaseModel, IMeasurementResult[R], Generic[R]):
    """Validated immutable MeasurementResult value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    value: R
    unit: str
    measurement: str
    evidence: tuple[str, ...] = ()

    def __init__(self, *args, **data):
        bind_fields(IMeasurementResult, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key)
            for key in domain_fields(IMeasurementResult)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IMeasurementResult, self
        ) == identity(IMeasurementResult, other)

    def __hash__(self):
        return hash(identity(IMeasurementResult, self))

    @property
    def status(self) -> Literal["defined", "undefined"]:
        return "undefined" if self.value is None else "defined"
