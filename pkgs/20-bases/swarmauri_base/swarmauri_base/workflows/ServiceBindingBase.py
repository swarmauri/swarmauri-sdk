"""Validate service details obtained through IServiceRegistry."""

from typing import Literal, Self
from pydantic import ConfigDict, model_validator
from swarmauri_core.workflows import IServiceBinding
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class ServiceBindingBase(IServiceBinding, ComponentBase):
    """Validate service details obtained through IServiceRegistry."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ServiceBindingBase"] = "ServiceBindingBase"
    resource: Literal["ServiceBinding"] = ResourceTypes.SERVICE_BINDING.value
    service: str
    subject: str
    audience: str
    endpoint: str
    protocol: str = "local"

    def __init__(self, *args, **data):
        bind_fields(IServiceBinding, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "service": self.service,
            "subject": self.subject,
            "audience": self.audience,
            "endpoint": self.endpoint,
            "protocol": self.protocol,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IServiceBinding, self
        ) == identity(IServiceBinding, other)

    def __hash__(self):
        return hash(identity(IServiceBinding, self))

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if not all((self.service, self.subject, self.audience, self.endpoint)):
            raise ValueError("Service binding fields must be non-empty")
        if self.protocol not in {"local", "http"}:
            raise ValueError("Unsupported invocation protocol")
        return self
