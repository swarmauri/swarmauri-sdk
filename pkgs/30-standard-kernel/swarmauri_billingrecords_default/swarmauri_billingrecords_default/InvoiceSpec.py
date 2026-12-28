from typing import Literal

from pydantic import Field
from swarmauri_base.billing import InvoiceSpecBase
from swarmauri_base.ComponentBase import ComponentBase

from .InvoiceLineItemSpec import InvoiceLineItemSpec


@ComponentBase.register_type(InvoiceSpecBase, "InvoiceSpec")
class InvoiceSpec(InvoiceSpecBase):
    """Invoice creation specification."""

    type: Literal["InvoiceSpec"] = "InvoiceSpec"
    line_items: tuple[InvoiceLineItemSpec, ...] = Field(
        default_factory=tuple,
        description="Line items that make up the invoice",
    )
