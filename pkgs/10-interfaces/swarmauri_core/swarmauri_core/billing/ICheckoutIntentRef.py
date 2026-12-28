from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingRef import IBillingRef


class ICheckoutIntentRef(IBillingRef):
    """Reference to a hosted checkout intent."""

    id: str
    url: str | None
