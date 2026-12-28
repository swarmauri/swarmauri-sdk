from collections.abc import Sequence

from .IBillingSpec import IBillingSpec
from .ISplitEntrySpec import ISplitEntrySpec


class ISplitSpec(IBillingSpec):
    """Split configuration specification for marketplace operations."""

    name: str | None
    billing_type: str | None
    currency: str | None
    entries: Sequence[ISplitEntrySpec]
