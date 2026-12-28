from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import IInvoiceSpec

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, resolve, to_payload
from .InvoiceLineItemSpecBase import InvoiceLineItemSpecBase


@ComponentBase.register_model()
class InvoiceSpecBase(IInvoiceSpec, ComponentBase):
    """Invoice creation specification."""

    type: Literal["InvoiceSpecBase"] = "InvoiceSpecBase"
    resource: Literal["InvoiceSpec"] = ResourceTypes.BILLING_INVOICE_SPEC.value
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "customer_id",
        "collection_method",
        "days_until_due",
        "metadata",
        "line_items",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    customer_id: str | None = Field(
        default=None,
        description="Identifier for the customer receiving the invoice",
    )
    collection_method: str | None = Field(
        default=None, description="Invoice collection method"
    )
    days_until_due: int | None = Field(
        default=None, description="Number of days until the invoice is due"
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None, description="Metadata attached to the invoice"
    )
    line_items: tuple[InvoiceLineItemSpecBase, ...] = Field(
        default_factory=tuple,
        description="Line items that make up the invoice",
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
