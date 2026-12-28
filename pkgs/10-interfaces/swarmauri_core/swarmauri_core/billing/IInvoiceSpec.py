from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingSpec import IBillingSpec
from .IInvoiceLineItemSpec import IInvoiceLineItemSpec


class IInvoiceSpec(IBillingSpec):
    """Invoice creation specification."""

    customer_id: str | None
    collection_method: str | None
    days_until_due: int | None
    metadata: Mapping[str, Any] | None
    line_items: Sequence[IInvoiceLineItemSpec]
