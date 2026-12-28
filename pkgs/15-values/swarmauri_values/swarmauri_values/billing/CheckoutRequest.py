from collections.abc import Mapping
from typing import Any, ClassVar

from pydantic import ConfigDict, BaseModel, Field, model_validator
from swarmauri_core.billing import ICheckoutRequest

from ._records import prepare_record, record_equal, resolve, to_payload


class CheckoutRequest(ICheckoutRequest, BaseModel):
    """Hosted checkout request specification."""

    model_config = ConfigDict(extra="allow")
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "quantity",
        "success_url",
        "cancel_url",
        "customer_email",
        "metadata",
        "idempotency_key",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    quantity: int = Field(
        default=1, description="Quantity of the price to purchase"
    )
    success_url: str | None = Field(
        default=None,
        description="URL the customer is redirected to after success",
    )
    cancel_url: str | None = Field(
        default=None,
        description="URL the customer is redirected to after cancellation",
    )
    customer_email: str | None = Field(
        default=None,
        description="Customer email used for the checkout session",
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None, description="Metadata forwarded to the provider checkout"
    )
    idempotency_key: str | None = Field(
        default=None,
        description="Optional idempotency key for the checkout session",
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
