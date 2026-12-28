from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec


class IPaymentMethodSpec(IBillingSpec):
    """Payment method creation specification."""

    billing_type: str | None
    billing_details: Mapping[str, Any] | None
    metadata: Mapping[str, Any] | None
