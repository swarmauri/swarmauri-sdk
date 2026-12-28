from typing import ClassVar, Literal

from pydantic import ConfigDict, Field, model_validator
from swarmauri_core.billing import IInvoiceLineItemSpec

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, to_payload


@ComponentBase.register_model()
class InvoiceLineItemSpecBase(IInvoiceLineItemSpec, ComponentBase):
    """Invoice line item specification."""

    type: Literal["InvoiceLineItemSpecBase"] = "InvoiceLineItemSpecBase"
    resource: Literal["InvoiceLineItemSpec"] = (
        ResourceTypes.BILLING_INVOICE_LINE_ITEM_SPEC.value
    )
    billing_fields: ClassVar[tuple[str, ...]] = (
        "price_id",
        "amount_minor",
        "currency",
        "description",
        "quantity",
    )
    model_config = ConfigDict(extra="ignore")
    price_id: str | None = Field(
        default=None,
        description="Identifier of an existing price to reference",
    )
    amount_minor: int | None = Field(
        default=None,
        description="Explicit amount in the smallest currency denomination",
    )
    currency: str | None = Field(
        default=None, description="Currency for custom invoice line items"
    )
    description: str | None = Field(
        default=None, description="Description shown on the invoice line"
    )
    quantity: int = Field(default=1, description="Quantity for the line item")

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
