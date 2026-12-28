from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import ICouponSpec

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, resolve, to_payload


@ComponentBase.register_model()
class CouponSpecBase(ICouponSpec, ComponentBase):
    """Coupon creation specification."""

    type: Literal["CouponSpecBase"] = "CouponSpecBase"
    resource: Literal["CouponSpec"] = ResourceTypes.BILLING_COUPON_SPEC.value
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "percent_off",
        "amount_off_minor",
        "currency",
        "duration",
        "metadata",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    percent_off: float | None = Field(
        default=None, description="Percentage discount for the coupon"
    )
    amount_off_minor: int | None = Field(
        default=None,
        description=(
            "Fixed amount discount in the smallest currency denomination"
        ),
    )
    currency: str | None = Field(
        default=None, description="Currency for fixed-amount coupons"
    )
    duration: str | None = Field(
        default=None, description="Duration for which the coupon applies"
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None, description="Metadata attached to the coupon"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
