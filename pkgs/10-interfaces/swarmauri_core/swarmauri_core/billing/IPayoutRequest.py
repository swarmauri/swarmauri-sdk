from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec


class IPayoutRequest(IBillingSpec):
    """Payout request specification."""

    amount_minor: int | None
    currency: str | None
    destination_account: str | None
    metadata: Mapping[str, Any] | None
