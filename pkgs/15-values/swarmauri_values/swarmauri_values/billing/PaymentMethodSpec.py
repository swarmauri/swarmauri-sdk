from collections.abc import Mapping
from typing import Any, ClassVar

from pydantic import ConfigDict, BaseModel, Field, model_validator
from swarmauri_core.billing import IPaymentMethodSpec

from ._records import prepare_record, record_equal, resolve, to_payload


class PaymentMethodSpec(IPaymentMethodSpec, BaseModel):
    """Payment method creation specification."""

    model_config = ConfigDict(extra="allow")
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "billing_type",
        "billing_details",
        "metadata",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    billing_type: str | None = Field(
        default=None, description="Payment method type"
    )
    billing_details: Mapping[str, Any] | None = Field(
        default=None,
        description="Billing details associated with the payment method",
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None, description="Metadata attached to the payment method"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
