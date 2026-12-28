from typing import Literal

from pydantic import Field
from swarmauri_base.billing import SubscriptionSpecBase
from swarmauri_base.ComponentBase import ComponentBase

from .SubscriptionItemSpec import SubscriptionItemSpec


@ComponentBase.register_type(SubscriptionSpecBase, "SubscriptionSpec")
class SubscriptionSpec(SubscriptionSpecBase):
    """Subscription creation specification."""

    type: Literal["SubscriptionSpec"] = "SubscriptionSpec"
    items: tuple[SubscriptionItemSpec, ...] = Field(
        default_factory=tuple,
        description="Collection of subscription items to provision",
    )
