from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec


class ICustomerSpec(IBillingSpec):
    """Customer creation specification."""

    name: str | None
    email: str | None
    metadata: Mapping[str, Any] | None
