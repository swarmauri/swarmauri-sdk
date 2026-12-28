from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec


class IPaymentIntentRequest(IBillingSpec):
    """Payment intent request specification."""

    amount_minor: int | None
    currency: str | None
    payment_method_id: str | None
    confirm: bool
    capture: bool
    metadata: Mapping[str, Any] | None
    idempotency_key: str | None
