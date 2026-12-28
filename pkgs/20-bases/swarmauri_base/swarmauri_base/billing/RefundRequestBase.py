from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import IRefundRequest

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, resolve, to_payload


@ComponentBase.register_model()
class RefundRequestBase(IRefundRequest, ComponentBase):
    """Refund request specification."""

    type: Literal["RefundRequestBase"] = "RefundRequestBase"
    resource: Literal["RefundRequest"] = (
        ResourceTypes.BILLING_REFUND_REQUEST.value
    )
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "amount_minor",
        "reason",
        "metadata",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    amount_minor: int | None = Field(
        default=None,
        description="Amount to refund in the smallest currency denomination",
    )
    reason: str | None = Field(
        default=None, description="Reason for issuing the refund"
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None, description="Metadata associated with the refund"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
