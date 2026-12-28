from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingRecord import IBillingRecord


class IBillingRef(IBillingRecord):
    """Base class shared across billing reference models."""

    provider: str
    raw: Mapping[str, Any]
