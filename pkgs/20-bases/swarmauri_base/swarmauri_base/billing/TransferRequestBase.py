from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import ITransferRequest

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, resolve, to_payload


@ComponentBase.register_model()
class TransferRequestBase(ITransferRequest, ComponentBase):
    """Balance transfer request specification."""

    type: Literal["TransferRequestBase"] = "TransferRequestBase"
    resource: Literal["TransferRequest"] = (
        ResourceTypes.BILLING_TRANSFER_REQUEST.value
    )
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "amount_minor",
        "currency",
        "destination_account",
        "metadata",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    amount_minor: int | None = Field(
        default=None,
        description=(
            "Amount to transfer in the currency's smallest denomination"
        ),
    )
    currency: str | None = Field(
        default=None, description="Currency of the transfer"
    )
    destination_account: str | None = Field(
        default=None, description="Destination account receiving the transfer"
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None, description="Metadata associated with the transfer"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
