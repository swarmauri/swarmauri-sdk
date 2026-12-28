from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingRef import IBillingRef


class IProductRef(IBillingRef):
    """Reference to a product managed by a billing provider."""

    id: str
    name: str | None
    description: str | None
    metadata: Mapping[str, Any] | None
