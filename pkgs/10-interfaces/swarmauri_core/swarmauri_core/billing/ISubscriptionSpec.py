from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec
from .ISubscriptionItemSpec import ISubscriptionItemSpec


class ISubscriptionSpec(IBillingSpec):
    """Subscription creation specification."""

    customer_id: str | None
    items: Sequence[ISubscriptionItemSpec]
    trial_end: int | None
    collection_method: str | None
    metadata: Mapping[str, Any] | None
