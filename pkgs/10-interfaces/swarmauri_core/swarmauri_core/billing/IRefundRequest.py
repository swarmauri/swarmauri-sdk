from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec


class IRefundRequest(IBillingSpec):
    """Refund request specification."""

    amount_minor: int | None
    reason: str | None
    metadata: Mapping[str, Any] | None
