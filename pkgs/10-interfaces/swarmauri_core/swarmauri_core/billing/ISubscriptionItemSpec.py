from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingRecord import IBillingRecord


class ISubscriptionItemSpec(IBillingRecord):
    """Individual subscription item entry."""

    price_id: str
    quantity: int
