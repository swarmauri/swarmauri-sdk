from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec


class IPromotionSpec(IBillingSpec):
    """Promotion creation specification."""

    coupon_id: str | None
    code: str | None
    metadata: Mapping[str, Any] | None
