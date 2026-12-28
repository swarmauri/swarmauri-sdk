from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import IProductRef

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, to_payload


@ComponentBase.register_model()
class ProductRefBase(IProductRef, ComponentBase):
    """Reference to a product managed by a billing provider."""

    type: Literal["ProductRefBase"] = "ProductRefBase"
    resource: Literal["ProductRef"] = ResourceTypes.BILLING_PRODUCT_REF.value
    billing_fields: ClassVar[tuple[str, ...]] = (
        "provider",
        "raw",
        "id",
        "name",
        "description",
        "metadata",
    )
    provider: str = Field(
        ..., description="Identifier for the billing provider"
    )
    raw: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Raw provider payload used to derive this reference.",
    )
    id: str = Field(..., description="Provider-specific product identifier")
    name: str | None = Field(
        default=None,
        description="Human-friendly product name returned by the provider",
    )
    description: str | None = Field(
        default=None,
        description="Product description supplied by the provider",
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None,
        description="Provider metadata associated with the product",
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
