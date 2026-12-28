from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingRef import IBillingRef


class IPriceRef(IBillingRef):
    """Reference to a price record managed by a billing provider."""

    id: str
    product_id: str | None
    currency: str | None
    unit_amount_minor: int | None
