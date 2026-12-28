from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec


class ICheckoutRequest(IBillingSpec):
    """Hosted checkout request specification."""

    quantity: int
    success_url: str | None
    cancel_url: str | None
    customer_email: str | None
    metadata: Mapping[str, Any] | None
    idempotency_key: str | None
