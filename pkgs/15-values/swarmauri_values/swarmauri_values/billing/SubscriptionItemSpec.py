from typing import ClassVar

from pydantic import BaseModel, ConfigDict, Field, model_validator
from swarmauri_core.billing import ISubscriptionItemSpec

from ._records import prepare_record, record_equal, to_payload


class SubscriptionItemSpec(ISubscriptionItemSpec, BaseModel):
    """Individual subscription item entry."""

    model_config = ConfigDict(extra="allow")
    billing_fields: ClassVar[tuple[str, ...]] = ("price_id", "quantity")
    model_config = ConfigDict(extra="ignore")
    price_id: str = Field(
        ..., description="Identifier of the price to subscribe to"
    )
    quantity: int = Field(
        default=1, description="Quantity for the subscription item"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
