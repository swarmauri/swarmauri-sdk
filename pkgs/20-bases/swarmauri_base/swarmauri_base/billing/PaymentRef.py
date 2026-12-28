from collections.abc import Mapping
from typing import Any, ClassVar

from pydantic import ConfigDict, BaseModel, Field, model_validator
from swarmauri_core.billing import IPaymentRef

from ._records import prepare_record, record_equal, to_payload


class PaymentRef(IPaymentRef, BaseModel):
    """Reference to a payment intent or object."""

    model_config = ConfigDict(extra="allow")
    billing_fields: ClassVar[tuple[str, ...]] = (
        "provider",
        "raw",
        "id",
        "status",
        "amount_minor",
        "currency",
    )
    provider: str = Field(
        ..., description="Identifier for the billing provider"
    )
    raw: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Raw provider payload used to derive this reference.",
    )
    id: str = Field(..., description="Provider-specific payment identifier")
    status: str | None = Field(
        default=None, description="Provider-specific payment status"
    )
    amount_minor: int | None = Field(
        default=None,
        description=(
            "Amount associated with the payment in the "
            "smallest currency denomination"
        ),
    )
    currency: str | None = Field(
        default=None, description="Currency code for the payment"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
