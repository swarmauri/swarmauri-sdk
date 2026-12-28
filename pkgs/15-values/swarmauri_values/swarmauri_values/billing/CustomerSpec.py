from collections.abc import Mapping
from typing import Any, ClassVar

from pydantic import ConfigDict, BaseModel, Field, model_validator
from swarmauri_core.billing import ICustomerSpec

from ._records import prepare_record, record_equal, resolve, to_payload


class CustomerSpec(ICustomerSpec, BaseModel):
    """Customer creation specification."""

    model_config = ConfigDict(extra="allow")
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "name",
        "email",
        "metadata",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    name: str | None = Field(default=None, description="Customer full name")
    email: str | None = Field(
        default=None, description="Customer email address"
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None, description="Metadata associated with the customer"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
