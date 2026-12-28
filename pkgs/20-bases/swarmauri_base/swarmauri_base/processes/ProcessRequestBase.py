"""Describe a command and its execution context."""

from typing import Literal, Mapping, Self
from pydantic import ConfigDict, model_validator
from swarmauri_core.processes import IProcessRequest
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class ProcessRequestBase(IProcessRequest, ComponentBase):
    """Describe a command and its execution context."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ProcessRequestBase"] = "ProcessRequestBase"
    resource: Literal["ProcessRequest"] = ResourceTypes.PROCESS_REQUEST.value
    argv: tuple[str, ...]
    cwd: str | None = None
    env: Mapping[str, str] | None = None
    timeout: float | None = None
    workspace: str | None = None

    def __init__(self, *args, **data):
        bind_fields(IProcessRequest, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "argv": self.argv,
            "cwd": self.cwd,
            "env": self.env,
            "timeout": self.timeout,
            "workspace": self.workspace,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IProcessRequest, self
        ) == identity(IProcessRequest, other)

    def __hash__(self):
        return hash(identity(IProcessRequest, self))

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if not self.argv or not self.argv[0]:
            raise ValueError("A command is required")
        if self.timeout is not None and self.timeout <= 0:
            raise ValueError("Timeout must be positive")
        return self
