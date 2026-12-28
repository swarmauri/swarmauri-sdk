from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingRef import IBillingRef


class ICustomerRef(IBillingRef):
    """Reference to a customer profile."""

    id: str
    email: str | None
    metadata: Mapping[str, Any] | None
