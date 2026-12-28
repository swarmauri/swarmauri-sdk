from collections.abc import Mapping
from typing import Any, ClassVar

from pydantic import ConfigDict, BaseModel, Field, model_validator
from swarmauri_core.billing import ICustomerRef

from ._records import prepare_record, record_equal, to_payload


class CustomerRef(ICustomerRef, BaseModel):
    """Reference to a customer profile."""

    model_config = ConfigDict(extra="allow")
    billing_fields: ClassVar[tuple[str, ...]] = (
        "provider",
        "raw",
        "id",
        "email",
        "metadata",
    )
    provider: str = Field(
        ..., description="Identifier for the billing provider"
    )
    raw: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Raw provider payload used to derive this reference.",
    )
    id: str = Field(..., description="Provider-specific customer identifier")
    email: str | None = Field(
        default=None, description="Customer email address"
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None,
        description="Provider metadata associated with the customer",
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
