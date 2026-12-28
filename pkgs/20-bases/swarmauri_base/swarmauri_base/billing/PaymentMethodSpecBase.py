from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import IPaymentMethodSpec

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, resolve, to_payload


@ComponentBase.register_model()
class PaymentMethodSpecBase(IPaymentMethodSpec, ComponentBase):
    """Payment method creation specification."""

    type: Literal["PaymentMethodSpecBase"] = "PaymentMethodSpecBase"
    resource: Literal["PaymentMethodSpec"] = (
        ResourceTypes.BILLING_PAYMENT_METHOD_SPEC.value
    )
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
