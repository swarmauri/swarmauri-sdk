from collections.abc import Mapping
from typing import Any, ClassVar

from pydantic import ConfigDict, BaseModel, Field, model_validator
from swarmauri_core.billing import ICheckoutIntentRef

from ._records import prepare_record, record_equal, to_payload


class CheckoutIntentRef(ICheckoutIntentRef, BaseModel):
    """Reference to a hosted checkout intent."""

    model_config = ConfigDict(extra="allow")
    billing_fields: ClassVar[tuple[str, ...]] = (
        "provider",
        "raw",
        "id",
        "url",
    )
    provider: str = Field(
        ..., description="Identifier for the billing provider"
    )
    raw: Mapping[str, Any] = Field(
        default_factory=dict,
        description="Raw provider payload used to derive this reference.",
    )
    id: str = Field(
        ..., description="Provider-specific checkout intent identifier"
    )
    url: str | None = Field(
        default=None,
        description="URL where the customer should complete the checkout",
    )

    _prepare = model_validator(mode="before")(prepare_record)
    to_payload = to_payload
    __eq__ = record_equal
