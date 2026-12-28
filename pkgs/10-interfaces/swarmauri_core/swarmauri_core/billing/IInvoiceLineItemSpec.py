from collections.abc import Mapping, Sequence
from typing import Any

from .IBillingRecord import IBillingRecord


class IInvoiceLineItemSpec(IBillingRecord):
    """Invoice line item specification."""

    price_id: str | None
    amount_minor: int | None
    currency: str | None
    description: str | None
    quantity: int
