"""Return the next durable scheduling boundary."""

from typing import Literal, Self, Any
from pydantic import ConfigDict
from swarmauri_core.executions import IDriverStep
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, payload_value


@ComponentBase.register_model()
class DriverStepBase(IDriverStep, ComponentBase):
    """Return the next durable scheduling boundary."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["DriverStepBase"] = "DriverStepBase"
    resource: Literal["DriverStep"] = ResourceTypes.DRIVER_STEP.value
    state: dict[str, Any]
    completed: bool = False
    waiting: bool = False
    result: Any = None

    def __init__(self, *args, **data):
        bind_fields(IDriverStep, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "state": payload_value(self.state),
            "completed": self.completed,
            "waiting": self.waiting,
            "result": payload_value(self.result),
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IDriverStep, self
        ) == identity(IDriverStep, other)

    def __hash__(self):
        return hash(identity(IDriverStep, self))
