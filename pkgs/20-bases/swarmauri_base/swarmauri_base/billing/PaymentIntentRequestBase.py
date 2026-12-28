from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import IPaymentIntentRequest

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, resolve, to_payload


@ComponentBase.register_model()
class PaymentIntentRequestBase(IPaymentIntentRequest, ComponentBase):
    """Payment intent request specification."""

    type: Literal["PaymentIntentRequestBase"] = "PaymentIntentRequestBase"
    resource: Literal["PaymentIntentRequest"] = (
        ResourceTypes.BILLING_PAYMENT_INTENT_REQUEST.value
    )
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "amount_minor",
        "currency",
        "payment_method_id",
        "confirm",
        "capture",
        "metadata",
        "idempotency_key",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    amount_minor: int | None = Field(
        default=None,
        description=(
            "Amount to collect in the currency's smallest denomination"
        ),
    )
    currency: str | None = Field(
        default=None, description="ISO currency code for the payment"
    )
    payment_method_id: str | None = Field(
        default=None, description="Identifier of an existing payment method"
    )
    confirm: bool = Field(
        default=False, description="Whether to confirm immediately"
    )
    capture: bool = Field(
        default=True,
        description="Whether to auto-capture the payment upon confirmation",
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None,
        description="Provider-specific metadata to attach to the payment",
    )
    idempotency_key: str | None = Field(
        default=None,
        description="Optional idempotency key for the payment intent",
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
