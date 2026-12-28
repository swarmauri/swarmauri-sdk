from collections.abc import Mapping
from typing import Any, ClassVar

from pydantic import ConfigDict, BaseModel, Field, model_validator
from swarmauri_core.billing import IInvoiceSpec

from ._records import prepare_record, record_equal, resolve, to_payload
from .InvoiceLineItemSpec import InvoiceLineItemSpec


class InvoiceSpec(IInvoiceSpec, BaseModel):
    """Invoice creation specification."""

    model_config = ConfigDict(extra="allow")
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
    line_items: tuple[InvoiceLineItemSpec, ...] = Field(
        default_factory=tuple,
        description="Line items that make up the invoice",
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
