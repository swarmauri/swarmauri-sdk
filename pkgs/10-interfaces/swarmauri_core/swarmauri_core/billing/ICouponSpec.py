from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec


class ICouponSpec(IBillingSpec):
    """Coupon creation specification."""

    percent_off: float | None
    amount_off_minor: int | None
    currency: str | None
    duration: str | None
    metadata: Mapping[str, Any] | None
