from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingRecord import IBillingRecord


class ISplitEntrySpec(IBillingRecord):
    """Individual split entry for marketplace operations."""

    account: str
    share: float
