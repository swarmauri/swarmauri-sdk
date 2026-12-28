from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import IPriceSpec

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, resolve, to_payload


@ComponentBase.register_model()
class PriceSpecBase(IPriceSpec, ComponentBase):
    """Price creation specification."""

    type: Literal["PriceSpecBase"] = "PriceSpecBase"
    resource: Literal["PriceSpec"] = ResourceTypes.BILLING_PRICE_SPEC.value
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "currency",
        "unit_amount_minor",
        "nickname",
        "metadata",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    currency: str | None = Field(
        default=None, description="ISO currency code for the price"
    )
    unit_amount_minor: int | None = Field(
        default=None,
        description=(
            "Unit amount represented in the currency's smallest denomination"
        ),
    )
    nickname: str | None = Field(
        default=None, description="Optional nickname for the price"
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None, description="Metadata to associate with the price"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
