from .pairwise import _MeasurementComponent
from typing import Literal, Any
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.measurements.types import IMeasurementResult


@ComponentBase.register_model()
class MeasurementResultBase(IMeasurementResult, _MeasurementComponent):
    """Validated immutable MeasurementResult value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["MeasurementResultBase"] = "MeasurementResultBase"
    resource: Literal["MeasurementResult"] = (
        ResourceTypes.MEASUREMENT_RESULT.value
    )
    value: Any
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
