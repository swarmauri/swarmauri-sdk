from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import IPromotionSpec

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, resolve, to_payload


@ComponentBase.register_model()
class PromotionSpecBase(IPromotionSpec, ComponentBase):
    """Promotion creation specification."""

    type: Literal["PromotionSpecBase"] = "PromotionSpecBase"
    resource: Literal["PromotionSpec"] = (
        ResourceTypes.BILLING_PROMOTION_SPEC.value
    )
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "coupon_id",
        "code",
        "metadata",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    coupon_id: str | None = Field(
        default=None,
        description="Coupon identifier associated with the promotion",
    )
    code: str | None = Field(
        default=None, description="Public code used to redeem the promotion"
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None, description="Metadata attached to the promotion"
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
