from collections.abc import Mapping
from typing import Any, ClassVar, Literal

from pydantic import Field, model_validator
from swarmauri_core.billing import IProductSpec

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

from ._records import prepare_record, record_equal, resolve, to_payload


@ComponentBase.register_model()
class ProductSpecBase(IProductSpec, ComponentBase):
    """Product creation specification."""

    type: Literal["ProductSpecBase"] = "ProductSpecBase"
    resource: Literal["ProductSpec"] = ResourceTypes.BILLING_PRODUCT_SPEC.value
    billing_fields: ClassVar[tuple[str, ...]] = (
        "payload",
        "name",
        "description",
        "metadata",
        "sku",
    )
    payload: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Provider-agnostic payload forwarded to the billing API.",
    )
    name: str | None = Field(default=None, description="Product display name")
    description: str | None = Field(
        default=None, description="Detailed description of the product"
    )
    metadata: Mapping[str, Any] | None = Field(
        default=None, description="Metadata to associate with the product"
    )
    sku: str | None = Field(
        default=None,
        description="Optional SKU identifier for inventory systems",
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
    resolve = resolve
