from typing import ClassVar, Literal

from pydantic import ConfigDict, Field, model_validator
from swarmauri_core.billing import ISubscriptionItemSpec

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, to_payload


@ComponentBase.register_model()
class SubscriptionItemSpecBase(ISubscriptionItemSpec, ComponentBase):
    """Individual subscription item entry."""

    type: Literal["SubscriptionItemSpecBase"] = "SubscriptionItemSpecBase"
    resource: Literal["SubscriptionItemSpec"] = (
        ResourceTypes.BILLING_SUBSCRIPTION_ITEM_SPEC.value
    )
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
