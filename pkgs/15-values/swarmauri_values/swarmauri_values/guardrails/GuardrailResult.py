"""A policy decision with optional diagnostic information."""

from swarmauri_core.guardrails import IGuardrailResult
from pydantic import BaseModel
from collections.abc import Mapping
from typing import Any, Self
from pydantic import ConfigDict, Field, model_validator
from swarmauri_values._record_fields import (
    bind_fields,
    identity,
    domain_fields,
)


class GuardrailResult(IGuardrailResult, BaseModel):
    """A policy decision with optional diagnostic information."""

    model_config = ConfigDict(frozen=True, extra="forbid")
    allowed: bool
    reason: str | None = None
    metadata: Mapping[str, Any] = Field(default_factory=dict)

    def __init__(self, *args, **data):
        bind_fields(IGuardrailResult, args, data)
        super().__init__(**data)

    @model_validator(mode="before")
    @classmethod
    def _validate_input(cls, data):
        if isinstance(data, dict):
            if "allowed" in data and not isinstance(data["allowed"], bool):
                raise TypeError("allowed must be a boolean")
            if "metadata" in data and not isinstance(
                data["metadata"], Mapping
            ):
                raise TypeError("metadata must be a mapping")
        return data

    def __bool__(self) -> bool:
        return self.allowed

    def _values(self) -> tuple:
        return identity(IGuardrailResult, self)

    def to_payload(self) -> dict[str, object]:
        keys = domain_fields(IGuardrailResult)
        return dict(zip(keys, self._values(), strict=True))

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and self._values() == other._values()

    def __hash__(self):
        return hash(self._values())
