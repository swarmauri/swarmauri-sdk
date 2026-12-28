from typing import Literal

from swarmauri_base.billing import SubscriptionItemSpecBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(SubscriptionItemSpecBase, "SubscriptionItemSpec")
class SubscriptionItemSpec(SubscriptionItemSpecBase):
    """Individual subscription item entry."""

    type: Literal["SubscriptionItemSpec"] = "SubscriptionItemSpec"
