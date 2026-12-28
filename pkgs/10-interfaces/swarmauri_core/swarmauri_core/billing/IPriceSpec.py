from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec


class IPriceSpec(IBillingSpec):
    """Price creation specification."""

    currency: str | None
    unit_amount_minor: int | None
    nickname: str | None
    metadata: Mapping[str, Any] | None
