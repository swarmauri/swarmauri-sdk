from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import IPriceRef

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, to_payload


@ComponentBase.register_model()
class PriceRefBase(IPriceRef, ComponentBase):
    """Reference to a price record managed by a billing provider."""

    type: Literal["PriceRefBase"] = "PriceRefBase"
    resource: Literal["PriceRef"] = ResourceTypes.BILLING_PRICE_REF.value
    billing_fields: ClassVar[tuple[str, ...]] = (
        "provider",
        "raw",
        "id",
        "product_id",
        "currency",
        "unit_amount_minor",
    )
    provider: str = Field(
        ..., description="Identifier for the billing provider"
    )
    raw: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Raw provider payload used to derive this reference.",
    )
    id: str = Field(..., description="Provider-specific price identifier")
    product_id: str | None = Field(
        default=None,
        description="Identifier of the product this price belongs to",
    )
    currency: str | None = Field(
        default=None, description="Currency code for the price"
    )
    unit_amount_minor: int | None = Field(
        default=None,
        description="Unit amount in the smallest currency denomination",
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
