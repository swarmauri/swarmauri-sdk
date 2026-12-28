from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec


class IProductSpec(IBillingSpec):
    """Product creation specification."""

    name: str | None
    description: str | None
    metadata: Mapping[str, Any] | None
    sku: str | None
