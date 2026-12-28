from typing import Literal

from swarmauri_base.billing import InvoiceLineItemSpecBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(InvoiceLineItemSpecBase, "InvoiceLineItemSpec")
class InvoiceLineItemSpec(InvoiceLineItemSpecBase):
    """Invoice line item specification."""

    type: Literal["InvoiceLineItemSpec"] = "InvoiceLineItemSpec"
