from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import ICustomerSpec

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, resolve, to_payload


@ComponentBase.register_model()
class CustomerSpecBase(ICustomerSpec, ComponentBase):
    """Customer creation specification."""

    type: Literal["CustomerSpecBase"] = "CustomerSpecBase"
    resource: Literal["CustomerSpec"] = (
        ResourceTypes.BILLING_CUSTOMER_SPEC.value
    )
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
