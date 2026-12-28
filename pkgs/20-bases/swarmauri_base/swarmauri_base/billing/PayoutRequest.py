from collections.abc import Mapping
from typing import Any, ClassVar

from pydantic import ConfigDict, BaseModel, Field, model_validator
from swarmauri_core.billing import IPayoutRequest

from ._records import prepare_record, record_equal, resolve, to_payload


class PayoutRequest(IPayoutRequest, BaseModel):
    """Payout request specification."""

    model_config = ConfigDict(extra="allow")
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "amount_minor",
        "currency",
        "destination_account",
        "metadata",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    amount_minor: int | None = Field(
        default=None,
        description="Amount to pay out in the smallest currency denomination",
    )
    currency: str | None = Field(
        default=None, description="Currency of the payout"
    )
    destination_account: str | None = Field(
        default=None,
        description="Destination account identifier for the payout",
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None, description="Metadata attached to the payout"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
