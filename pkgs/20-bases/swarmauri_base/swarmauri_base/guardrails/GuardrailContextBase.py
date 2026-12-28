"""An operation and optional inputs, outputs and policy-specific data."""

from typing import Literal
from swarmauri_core.guardrails import IGuardrailContext
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from collections.abc import Mapping
from typing import Any, Self, ClassVar
from pydantic import ConfigDict, Field, model_validator
from swarmauri_base._record_fields import bind_fields, identity, domain_fields


@ComponentBase.register_model()
class GuardrailContextBase(IGuardrailContext, ComponentBase):
    """An operation and optional inputs, outputs and policy-specific data."""

    type: Literal["GuardrailContextBase"] = "GuardrailContextBase"
    resource: Literal["GuardrailContext"] = (
        ResourceTypes.GUARDRAIL_CONTEXT.value
    )
    model_config = ConfigDict(frozen=True, extra="forbid")
    operation: str
    input: Any = None
    output: Any = None
    metadata: Mapping[str, Any] = Field(default_factory=dict)

    _context_fields: ClassVar[tuple[str, ...]] = ()

    def _project_metadata(self) -> None:
        """Specializations supply authoritative policy metadata."""

    def __init__(self, *args, **data):
        bind_fields(IGuardrailContext, args, data)
        super().__init__(**data)

    @model_validator(mode="before")
    @classmethod
    def _validate_input(cls, data):
        if isinstance(data, dict):
            if "metadata" in data and not isinstance(
                data["metadata"], Mapping
            ):
                raise TypeError("metadata must be a mapping")
        return data

    @model_validator(mode="after")
    def _validate_context(self) -> Self:
        if not self.operation.strip():
            raise ValueError("operation must be a nonempty string")
        self._project_metadata()
        return self

    def _values(self) -> tuple:
        return identity(IGuardrailContext, self) + tuple(
            getattr(self, key) for key in self._context_fields
        )

    def to_payload(self) -> dict[str, object]:
        keys = domain_fields(IGuardrailContext) + self._context_fields
        return dict(zip(keys, self._values(), strict=True))

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and self._values() == other._values()

    def __hash__(self):
        return hash(self._values())
