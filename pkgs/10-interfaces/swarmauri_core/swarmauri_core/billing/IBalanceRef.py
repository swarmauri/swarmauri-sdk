from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingRef import IBillingRef


class IBalanceRef(IBillingRef):
    """Reference describing a balance snapshot."""

    snapshot_id: str
    currency: str | None
    available_minor: int | None
